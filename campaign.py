"""Ticket scheduler. An adapter owns the deployment and independent recipient oracle."""
import concurrent.futures, json, os, signal, subprocess, sys, time
from pathlib import Path
import flight, hashlib
from accounting import require, read, dump, now, summarize
ROOT=Path(__file__).resolve().parent

def dispatch(adapter,folder):
    cmd=[sys.executable,'-B',str(adapter.resolve()),str(folder/'request.json')]
    progress=folder/'events.jsonl'
    if os.name=='nt':
        cmd=[sys.executable,str(ROOT/'winjob.py'),'--log',str(folder/'guard.jsonl'),
             '--seconds','300','--progress-seconds','95','--progress-file',str(progress),'--',*cmd]
    with (folder/'console.log').open('wb') as out:
        proc=subprocess.Popen(cmd,cwd=folder,stdout=out,stderr=subprocess.STDOUT,start_new_session=os.name!='nt')
        if os.name=='nt':return proc.wait()
        start=last=time.monotonic()
        size=0
        try:
            while proc.poll() is None:
                t=time.monotonic()
                if progress.exists() and progress.stat().st_size>size:
                    size=progress.stat().st_size
                    last=t
                if t-start>=300 or t-last>=95:return 124
                time.sleep(.1)
            return proc.returncode
        finally:
            try:os.killpg(proc.pid,signal.SIGKILL)
            except ProcessLookupError:pass
            proc.wait()

def attempt(job,adapter,folder,log):
    folder.mkdir(parents=True)
    dump(folder/'request.json',dict(job,root=str(ROOT)))
    ticket=job['ticket']
    log.chronicle('dispatch',ticket=ticket)
    begin=time.monotonic()
    rows=[]
    result=dict(outcome='hold')
    try:
        rc=dispatch(adapter,folder)
        tape=folder/'events.jsonl'
        if tape.exists():
            for line in tape.read_bytes().splitlines():
                row=json.loads(line)
                require(row.get('ticket')==ticket,'wrong ticket')
                require(row.get('kind')!='supervisor','reserved event')
                row['event_id']=ticket+'#'+row['event_id']
                if 'usage_id' in row:row['usage_id']=ticket+'#'+row['usage_id']
                rows.append(row)
            summarize(rows)
            for row in rows:log.append(row)
        require(rc==0,'adapter exit '+str(rc))
        require(rows,'missing operations')
        value=read(folder/'result.json')
        require(value['ticket']==ticket and value['subject']==job['subject'],'wrong result')
        require(value['outcome'] in ('pass','fail','hold'),'invalid verdict')
        require(isinstance(value['evidence'],str) and value['evidence'].strip(),'missing witness')
        if value['outcome']=='pass':
            require(value.get('verified') is True and any(
                r.get('consumed') is True and r.get('accepted') is not False and r['outcome']=='pass' and
                r['event_id']==ticket+'#'+value.get('witness_event','') for r in rows),
                'missing verified recipient')
        result=value
    except (OSError,KeyError,ValueError,TypeError,AttributeError,subprocess.SubprocessError) as exc:
        result['reason']=str(exc)
    result.update(ticket=ticket,folder=folder.name,duration_ms=round((time.monotonic()-begin)*1000,3))
    if 'reason' in result:
        log.append(dict(event_id=ticket+'!incomplete',kind='supervisor',actor='battery',
                        operator='coverage',target=ticket,outcome='hold'))
    log.chronicle('result',ticket=ticket,result=result['outcome'])
    return result

def chain(job,adapter,base,log):
    history=[]
    causes=set()
    for depth in range(4):
        current=dict(job,attempt=depth,previous=history[-1] if history else None)
        if depth:current['ticket']+=f'/child-{depth}'
        result=attempt(current,adapter,base.with_name(base.name+'-'+str(depth)),log)
        history.append(result)
        cause=result.get('cause')
        if (result['outcome']!='fail' or result.get('retry') is not True or
            not isinstance(cause,str) or not cause.strip() or cause in causes):break
        causes.add(cause)
    return dict(ticket=job['ticket'],outcome=result['outcome'],attempts=history)

def check_inputs():
    registry=read(ROOT/'registry.json')
    tickets={}
    def sha(b):return hashlib.sha256(b).hexdigest()
    for r in registry:
        a=r['payload']
        digest=sha(json.dumps(a,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())
        require(r['pin']==r['key']+'@'+digest,'bad subject pin')
        for k,h in [('path','sha256'),('public_copy','sha256'),('work_orders','scenarios')]:
            if k in a:require(sha((ROOT/a[k]).read_bytes())==a[h],'changed '+a[k])
        for ticket in r['consumers']:
            require(ticket not in tickets,'multiple subjects')
            tickets[ticket]=r['pin']
    require(tickets=={j['ticket']:j['subject'] for j in read(ROOT/'queue.json')},'queue subject mismatch')

def execute(args,log):
    check_inputs()
    queue=[j for j in read(ROOT/'queue.json') if j['wave']<=args.through]
    require(len(set(j['ticket'] for j in queue))==len(queue),'duplicate tickets')
    completed={}
    start=time.monotonic()
    cases=flight.self_test(args.relay)['cases']
    require([r['case'] for r in cases]==[j['world'] for j in queue if j['wave']==0],'wrong controls')
    elapsed=round(1000*(time.monotonic()-start),3)
    for j,c in zip(queue,cases):
        t=j['ticket']
        require(c['result']==('PASS' if c['case']=='clean control' else 'REJECTED'),'failed flight control')
        completed[t]=dict(ticket=t,outcome='pass',evidence=c)
        log.append(dict(event_id=t,kind='mechanical',actor='flight',operator=c['case'],
                        target='relay',input_tokens=0,output_tokens=0,outcome='pass'))
    log.chronicle('flight',duration_ms=elapsed)
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        for wave in range(1,args.through+1):
            pending=[(i,j) for i,j in enumerate(queue) if j['wave']==wave]
            blocked=any(v['outcome']!='pass' for v in completed.values())
            while pending:
                ready=[(i,j) for i,j in pending if all(t in completed for t in j['requires'])]
                require(ready,'unresolved dependencies')
                batch=[]
                for i,j in ready:
                    if batch and (batch[0][1]['schedule']!='parallel' or j['schedule']!='parallel'):break
                    batch.append((i,j))
                    if len(batch)>=args.jobs:break
                futures=[]
                for i,j in batch:
                    pending.remove((i,j))
                    t=j['ticket']
                    bad=any(completed[k]['outcome']!='pass' for k in j['requires'])
                    if blocked or not args.adapter or (bad and j['world']!='recheck'):
                        reason='wave blocked' if blocked else 'no adapter' if not args.adapter else 'dependency held'
                        completed[t]=dict(ticket=t,outcome='hold',reason=reason)
                        continue
                    j=dict(j,dependencies={k:completed[k].get('attempts',[{}])[-1].get('folder') for k in j['requires']})
                    futures.append(pool.submit(chain,j,args.adapter,log.folder/f'case-{i}',log))
                for f in futures:
                    r=f.result()
                    completed[r['ticket']]=r
    return [completed[j['ticket']] for j in queue]
