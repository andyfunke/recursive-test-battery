"""Run controlled worlds, ingest Horus evidence, or dispatch a bounded campaign."""
import argparse, concurrent.futures, json, time
from pathlib import Path
from accounting import Ledger, read, dump, require, now

ROOT=Path(__file__).resolve().parent
WORLDS={'clean':(), 'lawful':('clean',),'A':('clean',),'B':('clean',),
        'W':('clean',),'AB':('A','B'),'restored':('AB',)}

def local(args,log):
    from localrun import run
    subjects=sorted(p.stem for p in (ROOT/'specs').glob('*.md'))
    if not args.all:
        require(args.spec in subjects,'unknown spec')
        subjects=[args.spec]
    require(not args.source or len(subjects)==1,'select one spec for external source')
    def walk(slug):
        seen={}
        def visit(world):
            if world in seen:return seen[world]
            deps=[visit(d) for d in WORLDS[world]]
            ticket=slug+'/'+world
            if any(d['outcome']!='pass' for d in deps):
                result=dict(outcome='hold',reason='unverified prerequisite')
            else:
                log.chronicle('dispatch',ticket=ticket)
                start=now()
                t=time.monotonic()
                result=run(slug,world,log.folder/'work',args.source)
                event=dict(event_id=ticket,actor='battery',operator=world,target=slug,
                           kind='mechanical',started=start,finished=now(),
                           duration_ms=round((time.monotonic()-t)*1000,3),
                           input_tokens=0 if not args.source else None,
                           output_tokens=0 if not args.source else None,
                           **{k:result[k] for k in ('checks','failed_checks','outcome')})
                log.append(event)
                if world=='AB' and result['outcome']=='pass':
                    singles=set(deps[0]['red_ids']+deps[1]['red_ids'])
                    pair=set(result['red_ids'])
                    ga,gb,gab=[set(x['evidence']['suite']['failure_names']) for x in (*deps,result)]
                    result.update(generated_masked=sorted((ga|gb)-gab),generated_emerging=sorted(gab-(ga|gb)))
                    result.update(masked=sorted(singles-pair),emerging=sorted(pair-singles))
            result.update(ticket=ticket,requires=[d['ticket'] for d in deps])
            seen[world]=result
            log.chronicle('result',ticket=ticket,result=result['outcome'])
            return result
        for world in args.world or WORLDS:visit(world)
        return list(seen.values())
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        return [r for group in pool.map(walk,subjects) for r in group]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    commands=p.add_subparsers(required=True,dest='cmd')
    for name in ('run','audit','report','campaign'):
        sub=commands.add_parser(name)
        sub.add_argument('--out',type=Path,required=True)
        sub.add_argument('--silent',action='store_true')
        if name in ('run','campaign'):
            sub.add_argument('--jobs',type=int,choices=range(1,5),default=4)
        if name=='run':
            sub.add_argument('--spec',default='cascade01-duplex')
            sub.add_argument('--all',action='store_true')
            sub.add_argument('--source',type=Path)
            sub.add_argument('--world',action='append',choices=WORLDS)
        elif name=='campaign':
            sub.add_argument('--through',type=int,choices=range(8),default=0)
            sub.add_argument('--adapter',type=Path)
            sub.add_argument('--relay',type=Path,default=ROOT/'fixtures/relay')
        else:sub.add_argument('path',type=Path)
    args=p.parse_args()
    log=Ledger(args.out.resolve(),args.silent)
    elapsed=None
    if args.cmd=='run':
        jobs=local(args,log)
    elif args.cmd=='campaign':
        from campaign import execute
        jobs=execute(args,log)
    else:
        if args.cmd=='audit':
            import horus
            rows=list(horus.events(args.path))
        else:
            rows=[json.loads(x) for x in args.path.read_bytes().splitlines()]
        require(rows,'empty evidence')
        for row in rows:log.append(row)
        jobs=[]
        elapsed=-1
    log.close(jobs,elapsed)
    return int(any(r['outcome']!='pass' for r in jobs))

if __name__=='__main__':raise SystemExit(main())
