"""Offline discrimination test on the ten trusted emissions. Run only on this deck and trusted generated Python."""
import json,sys,ast,hashlib,re
from pathlib import Path

D=Path(__file__).resolve().parent
# An application-level wiring error is scoped to the root boundary. Leaf modules stay pristine.
wires=[
('ink(sheets(3))','ink(3)',14,'Page count passed straight to billing'),
('charge(metered(76))','charge(metered(metered(76)))',240,'Grace deducted twice'),
('postage(heavier(1, bulk(5001)))','postage(heavier(1, bulk(5000)))',450,'Old box volume retained on refresh'),
('quarters(net(span(1430, 20), 15))','quarters(net(span(1430, 20), 0))',1,'Overnight break dropped'),
('right(inset(fit(100)), fit(100))','right(inset(fit(90)), fit(100))',130,'Inset from the prior image'),
('reserve(pieces(3))','reserve(3)',30,'Cartons sent as pieces'),
('due(combine(mono(3), colour(2)))','due(combine(mono(2), colour(3)))',101,'Counts bound to opposite printer queues'),
('top(height(sample(30, 20), scale(1)))','top(height(sample(30, 20), scale(0)))',85,'Previous view ID sent on tab change'),
('price(sell(party(2, 1)))','sell(party(2, 1)); price(seats())',2400,'Remaining seats used as sold count'),
('pixels(places(send(boxes(2, cartons(11)))), pitch(1))','pixels(places(remaining()), pitch(1))',100,'Panel rendered before stock update')]
def require(ok,why):
    if not ok:raise ValueError(why)
def observe(modules,steps):
    # Fresh namespaces for each scenario, persistent state within it.
    env={}
    for code in modules.values():
        space={}
        exec(code,space)
        env.update({k:v for k,v in space.items() if callable(v) and not k.startswith('_')})
    observed=[]
    def run(n):
        if isinstance(n,ast.Constant):return n.value
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub):return -run(n.operand)
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and not n.keywords:return env[n.func.id](*(run(a) for a in n.args))
        raise ValueError('unsupported witness syntax')
    for part in steps.split('; '):
        node=ast.parse(part,mode='eval').body
        try: observed.append(run(node))
        except (ValueError,LookupError,PermissionError,OverflowError) as exc:
            if type(exc) not in (ValueError,LookupError,PermissionError,OverflowError):raise
            observed.append(type(exc).__name__)
    return observed
def test(modules,example):
    steps,want=example.split(' -> ')
    expected=int(want) if want.lstrip('-').isdigit() else want
    actual=observe(modules,steps)[-1]
    return type(actual)==type(expected) and actual==expected
def mutate(modules,fault):
    out=modules.copy()
    found=0
    for key,text in modules.items():
        start=text.find('def '+fault['function']+'(')
        if start<0:continue
        end=text.find('\ndef ',start+1)
        if end<0:end=len(text)
        body=text[start:end]
        old=fault['original']
        if old.startswith('ceil('):old=re.sub(r'ceil\((\w+) / (\d+)\)',r'-( -\1 // \2)',old).replace(' ','')
        if old.startswith('-('):old=old.replace('//',' // ')
        require(body.count(old)==1,(key,old,body))
        out[key]=text[:start]+body.replace(old,fault['replacement'])+text[end:]
        found+=1
    require(found==1,fault)
    return out
def qualify(j,folder,wire):
    mods={f:(folder/(f.lower()+'.py')).read_text(encoding='utf8') for f in j['features']}
    for f in mods:
        if folder.parent.name=='suites':
            require((folder/(f.lower()+'.py')).is_file(),f)
            continue
        receipt=json.loads((folder/(f+'.result.json')).read_bytes())
        require(receipt['state']=='written' and not receipt['open'] and hashlib.sha256(mods[f].encode()).hexdigest()==receipt['files'][f.lower()+'.py'],f)
    controls={r['id']+'/'+k:v for r in j['rows'] for k,v in zip(('positive','adverse','invariant'),r['tests'])}
    controls.update({'whole/'+str(i):v for i,v in enumerate(j['root']['tests'])})
    controls.update({'extra/'+str(i):v for i,v in enumerate(j['checks'])})
    controls.update({'target/'+str(i):v['witness'] for i,v in enumerate(j['faults'])})
    failed=lambda m:[k for k,v in controls.items() if not test(m,v)]
    clean=failed(mods)
    require(not clean,(j['slug'],[(k,controls[k]) for k in clean]))
    trials=[]
    for i,f in enumerate(j['faults']):
        changed=mutate(mods,f)
        reds=failed(changed)
        require('target/'+str(i) in reds,(f,reds))
        trials.append(dict(fault=f,red=reds,owner=next(k for k in changed if changed[k]!=mods[k])))
    # Real changes to an expression, not just bytes.
    # Unary plus can change precedence, so wrap the whole integer result.
    equivalent={k:re.sub(r'(?m)^( +)return (.+)$',r'\1return +(\2)',v) for k,v in mods.items()}
    require(equivalent!=mods and not failed(equivalent),'lawful rewrite rejected')
    correct,wrong,want,why=wire
    require(observe(mods,correct)[-1]==want,(j['slug'],correct))
    bad=observe(mods,wrong)[-1]
    require(bad!=want,(j['slug'],wrong))
    return dict(spec=j['slug'],observations=len(controls),row_examples=len(j['rows'])*3,clean='PASS',lawful='PASS',mutations=trials,
                wire=dict(expected=want,actual=bad,correct=correct,wrong=wrong,story=why,local_bodies_unchanged=True))
if __name__=='__main__':
    jobs=json.loads((D/'controls.json').read_bytes())
    results=[]
    for j,w in zip(jobs,wires,strict=True):
        result=qualify(j,D/sys.argv[1]/j['slug'],w)
        results.append(result)
        print(j['slug'],result['observations'],[len(t['red']) for t in result['mutations']],result['wire']['actual'])
    (D/'observations.json').write_text(json.dumps(results,indent=2))

