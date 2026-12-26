"""Run the unedited pinned TestGen tests on clean, lawful, faulty and reverted code copies."""
import json, re, shutil, subprocess, sys, uuid
from probe import mutate,require,D

def run(source,modules,total):
    tmp=D/('work-'+uuid.uuid4().hex)
    tmp.mkdir()
    try:
        shutil.copytree(source/'tests',tmp/'tests')
        for key,body in modules.items():(tmp/(key.lower()+'.py')).write_bytes(body.encode())
        p=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s','tests'],cwd=tmp,
                         timeout=15,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        output=p.stdout.decode('utf8','replace').replace('\r\n','\n')
        require(f'Ran {total} tests' in output and 'ERROR:' not in output and 'skipped=' not in output,output[-300:])
        failures=re.findall(r'^FAIL: (.+)$',output,re.M)
        require((p.returncode==0 and not failures and output.strip().endswith('OK')) or
                (p.returncode==1 and failures and 'FAILED (' in output),output[-300:])
        return failures
    finally:shutil.rmtree(tmp)
def replay():
    results=[]
    totals={r['name']:r['passed'] for r in json.loads((D/'q2.json').read_bytes())}
    for j in json.loads((D/'controls.json').read_bytes()):
        name=j['slug']
        d=D/'suites'/name
        m={f:(d/(f.lower()+'.py')).read_text(encoding='utf8') for f in j['features']}
        alt={k:re.sub(r'(?m)^( +)return (.+)$',r'\1return +(\2)',v) for k,v in m.items()}
        a,b=j['faults']
        ma,mb=mutate(m,a),mutate(m,b)
        both=mutate(ma,b)
        require(mutate(mb,a)==both,'overlapping mutation sites')
        out=dict(spec=name,count=totals[name],worlds={})
        for label,code in [('clean',m),('lawful',alt),('A',ma),('B',mb),('AB',both),('restored',m)]:
            red=run(d,code,totals[name])
            if label in ('clean','lawful','restored'):require(not red,(name,label,red))
            out['worlds'][label]=red
        results.append(out)
        print(name,[len(v) for v in out['worlds'].values()],flush=True)
    (D/'replay.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':replay()
