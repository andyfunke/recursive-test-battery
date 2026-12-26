"""Author the ten Jacquard commissions. Literal expected outcomes are fixed before product generation."""
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
(D/'specs').mkdir(exist_ok=True)
cases=[]
def spec(slug,title,intent):
    global job
    job=dict(slug=slug,title=title,intent=intent,features={},rows=[],faults=[],checks=[])
    cases.append(job)
def feature(name,goal,after=''):
    global owner
    owner=name
    job['features'][name]=dict(goal=goal,after=after.split(),ops=[])
def row(kind,op,when,expr,desc,examples,witness='val'):
    if op!='-' and op not in job['features'][owner]['ops']:job['features'][owner]['ops'].append(op)
    first=examples.split('|')[0]
    witness='sig' if first.endswith('Error') else 'state' if ';' in first else 'val'
    n=len(job['rows'])+1
    tests=examples.split('|')
    assert len(tests)==3 and all(' -> ' in t for t in tests)
    job['rows'].append(dict(id=f'R{n:02}.1-{owner}',owner=owner,kind=kind,op=op,when=when,expr=expr,description=desc,tests=tests,witness=witness))
def calc(op,expr,desc,ex,when='-'):row('Calculation',op,when,'result = '+expr,desc,ex)
def refuse(op,cond,desc,ex,error='ValueError'):row('Refusal',op,cond,error,desc,ex,'sig')
def initial(expr,desc,ex):row('Kept thing','-','-',expr,desc,ex,'val')
def update(op,expr,desc,ex):row('Transition',op,'-',expr,desc,ex,'state')
def join(expr,desc,ex):
    global owner
    owner='ROOT'
    row('Join','-','-',expr,desc,ex,'state' if ';' in ex else 'val')
def fault(fn,old,new,story,witness):
    job['faults'].append(dict(function=fn,original=old,replacement=new,story=story,witness=witness))
def check(*checks):job['checks'].extend(checks)
def limit(op,arg,lo,hi,ex):
    refuse(op,f'type({arg}) is not int or {arg} < {lo} or {arg} > {hi}',f'{arg} must be an integer from {lo} through {hi} inclusive. Reject booleans and out-of-range or non-integer values with ValueError.',ex)
def emit(j):
    rows=j['rows'];fs=j['features']
    lines=['# '+j['title'],'',j['intent'],'','Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.','','## Rules','']
    for i,r in enumerate(rows,1):
        op=r['op'] if r['op']!='-' else r['expr']
        src=f"`{op}` {r['description']}"
        lines.append(f"R{i:02} • {r['kind']} {i} • {r['owner']}. {src}")
        lines.append('')
        r['source']=src
    root=j['root']
    lines.extend(['## Root acceptance','',f"The complete call `{root['expression']}` {root['purpose']}",'','Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.','',*['- `'+s+'`' for s in root['tests']],''])
    def table(keys):
        lines.extend(['| '+' | '.join(keys.split('/'))+' |','|'+'---|'*len(keys.split('/'))])
    def entry(*cells):lines.append('| '+' | '.join(cells)+' |')
    def code(x):return x if x in ('-','otherwise') else '`'+x+'`'
    lines.extend(['## Rows',''])
    table('Row/Operation/Kind/When/Declares/Positive/Adverse twin/Invariant twin/Witness/Unresolved/Source')
    for r in rows:
        entry(r['id'],code(r['op']),r['kind'],code(r['when']),code(r['expr']),*map(code,r['tests']),r['witness'],'-',r['source'])
    lines.extend(['','## Epochs',''])
    table('Epoch/Module/Contract')
    for f,v in fs.items():
        ids=[r['id'].split('.')[0] for r in rows if r['owner']==f]
        span=ids[0]+(' to '+ids[-1] if len(ids)>1 else '')
        entry(f,f.lower()+'.py',(', '.join(v['after']) or 'none')+' ~ '+v['goal']+' ~ '+span)
    lines.extend(['','## Ports',''])
    table('Port/Producer/Consumer/Operations')
    def typed(op):
        name,args=op[:-1].split('(')
        return name+'('+', '.join(a.strip()+': int' for a in args.split(',') if a)+'): int'
    for f,v in fs.items():
        readers=[k for k,s in fs.items() if f in s['after']]
        entry(f.lower()+'out',f,', '.join(readers) or 'ROOT',code('; '.join(map(typed,v['ops']))))
    (D/'specs'/(j['slug']+'.md')).write_bytes(('\n'.join(lines)+'\n').encode())
