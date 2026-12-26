"""Mechanical component adapter for waves 1-2 on a fully regenerated deck."""
from pathlib import Path
import hashlib, json, os, sys, time

def main():
    request=Path(sys.argv[1])
    q=json.loads(request.read_bytes())
    sys.path.insert(0,q['root'])
    from accounting import read, dump, require, now
    from localrun import run
    root=Path(q['root'])
    ticket=q['ticket']
    slug=ticket.split('/')[0]
    require(q['wave'] in (1,2) and q['route']=='native','unsupported route')
    reg=next(x for x in read(root/'registry.json') if x['pin']==q['subject'])
    require(reg['mint']['slug']==slug and ticket in reg['consumers'],'unexpected subject')
    source=Path(os.environ['REGENERATED'])
    require(source.is_absolute(),'REGENERATED must be absolute')
    result=next(r for r in read(source/'results.json') if r['name']==slug)
    require(result.get('at')=='finished' and result.get('pins_verified') is True
            and not result.get('error') and all(not t['open'] for t in result['tests'].values()),
            'qualification missing or incomplete')
    for module in (root/'suites'/slug).glob('*.py'):
        require(module.read_bytes()==(source/slug/module.name).read_bytes(),'reproduction mismatch '+module.name)
    start=time.monotonic()
    seen=run(slug,q['world'],Path.cwd()/'work',source/slug)
    dump(Path('observation.json'),seen)
    ok=seen['outcome']=='pass'
    event=dict(event_id='probe',ticket=ticket,kind='mechanical',actor='battery',
               operator=q['world'],target=slug,outcome=seen['outcome'],consumed=ok,
               checks=seen['checks'],failed_checks=seen['failed_checks'],
               duration_ms=1000*(time.monotonic()-start),input_tokens=0,output_tokens=0,
               finished=now())
    Path('events.jsonl').write_text(json.dumps(event)+'\n',encoding='utf8')
    dump(Path('result.json'),dict(ticket=ticket,subject=q['subject'],outcome=seen['outcome'],
         verified=ok,witness_event='probe',evidence='observation.json',boundary='local component'))

if __name__=='__main__':main()
