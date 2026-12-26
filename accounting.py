"""Telemetry for exact occurrences. Observations, worker exits and recipient effects stay separate."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
import csv
import json
import math
import time
from threading import RLock
def synchronized(fn):
    def call(self,*args,**kwargs):
        with self.lock:return fn(self,*args,**kwargs)
    return call

OUTCOMES = ('pass','fail','hold','unknown')
KINDS = ('mechanical','patron','rule','unknown','supervisor')

def now():
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds')

def require(ok, why):
    if not ok:
        raise ValueError(why)

def dump(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False)+'\n',encoding='utf8')

def read(path):
    return json.loads(Path(path).read_bytes())

def validate(row):
    for k in ('event_id','actor','operator','target'):
        require(isinstance(row.get(k),str) and row[k].strip(), 'missing '+k)
    require(row.get('outcome') in OUTCOMES and row.get('kind') in KINDS,'unknown operation classification')
    for key in ('input_tokens','output_tokens','cached_input_tokens','checks','failed_checks'):
        n=row.get(key)
        require(n is None or type(n) is int and n>=0, 'invalid '+key)
    for key in ('accepted','returned','consumed'):
        require(row.get(key) is None or type(row[key]) is bool,'invalid '+key)
    if row.get('failed_checks') is not None:
        require(row.get('checks') is not None and row['failed_checks']<=row['checks'],'check count mismatch')
    d=row.get('duration_ms')
    require(d is None or type(d) in (float,int) and math.isfinite(d) and d>=0,'invalid duration')
    if row.get('usage_id') is not None:
        require(isinstance(row['usage_id'],str) and row['usage_id'].strip(),'invalid usage identity')

def counts(rows):
    return dict(operations=len(rows),**{x:sum(r['outcome']==x for r in rows) for x in OUTCOMES})

def summarize(rows,wall_ms=None):
    ids=set()
    groups=defaultdict(list)
    usage={}

    for r in rows:
        validate(r)
        require(r['event_id'] not in ids,'duplicate event '+r['event_id'])
        ids.add(r['event_id'])
        groups[(r['actor'],r['operator'],r['kind'],r['target'])].append(r)
        if r['kind']=='rule':continue
        pair=(r.get('input_tokens'), r.get('output_tokens'))
        key=r.get('usage_id') or r['event_id']
        if key in usage:require(usage[key]==pair,'conflicting token receipts')
        usage[key]=pair
    missing=[k for k,v in usage.items() if None in v]
    observed=[v for v in usage.values() if None not in v]
    inp=sum(p[0] for p in observed)
    out=sum(p[1] for p in observed)
    fire=[r for r in rows if r['kind']=='patron']
    by_actor=defaultdict(list)
    for row in fire:by_actor[row['actor']].append(row)
    duration=[r['duration_ms'] for r in rows if r.get('duration_ms') is not None]
    timed=[r for r in rows if r.get('checks') is not None]
    return dict(
        wall_ms=wall_ms, summed_operation_ms=round(sum(duration),3) if duration else None,
        operations_with_timing=len(duration),
        operations=counts([r for r in rows if r['kind'] not in ('rule','supervisor')]),
        by_kind={k:counts([r for r in rows if r['kind']==k]) for k in KINDS},
        check_observations=sum(r['checks'] for r in timed),
        red_observations=sum(r.get('failed_checks') or 0 for r in timed),
        patron_fires=len(fire),patrons={a:counts(v) for a,v in by_actor.items()},
        patron_evidence={k:dict(Counter(str(r.get(k)) for r in fire)) for k in ('returned','accepted','consumed')},
        tokens=dict(input_observed=inp if observed else None,output_observed=out if observed else None,
                    total=inp+out if usage and not missing else None,
                    complete=bool(usage) and not missing,usage_units=len(usage),
                    covered=len(observed),missing=len(missing)),
        targets=[dict(actor=k[0],operator=k[1],kind=k[2],target=k[3],**counts(v))
                 for k,v in sorted(groups.items())])

class Ledger:
    def __init__(self,folder,silent=False):
        self.folder=Path(folder)
        self.folder.mkdir(parents=True,exist_ok=False)
        self.start=time.monotonic()
        self.rows=[]
        self.ids=set()
        self.lock=RLock()
        self.silent=silent
        self.chronicle('start')

    @synchronized
    def chronicle(self,phase,**kw):
        data=dict(utc=now(),phase=phase,**kw)
        with (self.folder/'timeline.jsonl').open('a',encoding='utf8') as f:
            print(json.dumps(data,ensure_ascii=False),file=f)
        if not self.silent:
            print(data['utc'],phase,kw.get('ticket',''),kw.get('result',''),flush=True)

    @synchronized
    def append(self,r):
        validate(r)
        require(r['event_id'] not in self.ids,'duplicate event id')
        self.ids.add(r['event_id'])
        r=dict(r,recorded_at=now())
        with (self.folder/'events.jsonl').open('a',encoding='utf8') as f:
            print(json.dumps(r,ensure_ascii=False,allow_nan=False),file=f)
        self.rows.append(r)

    def close(self,results,elapsed=None):
        elapsed=round(1000*(time.monotonic()-self.start),3) if elapsed is None else elapsed
        self.chronicle('finish')
        s=summarize(self.rows,elapsed if elapsed>=0 else None)
        s['jobs']=dict(Counter(r['outcome'] for r in results))
        dump(self.folder/'summary.json',s)
        dump(self.folder/'jobs.json',results)
        with (self.folder/'targets.csv').open('w',encoding='utf8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=['actor','operator','kind','target','operations',*OUTCOMES])
            writer.writeheader()
            for r in s['targets']:
                writer.writerow({k:("'"+v if isinstance(v,str) and v.lstrip().startswith(('=','-','+','@')) else v) for k,v in r.items()})
        overview={k:v for k,v in s.items() if k not in ('targets',)}
        print(json.dumps(overview,indent=2),flush=True)
        print(self.folder.resolve(),flush=True)
        return s
