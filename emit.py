"""Drive the pinned Python emitter for this frozen deck only. Write candidates to a fresh directory."""
import json,subprocess,sys,os
from pathlib import Path
from preflight import PATRONS
d=Path(__file__).resolve().parent
os.environ['PYTHONUTF8']='1'
out=d/sys.argv[1]
out.mkdir(exist_ok=False)
for j in json.loads((d/'controls.json').read_bytes()):
    target=out/j['slug']
    target.mkdir()
    for name in j['features']:
        job=target/(name+'.json')
        job.write_text(json.dumps(dict(emit='python',node=name,spec=str(d/'specs'/(j['slug']+'.md')),out=str(target))),encoding='utf8')
        r=subprocess.run([sys.executable,'-B',str(PATRONS/'codegen/engine.py'),str(job)],capture_output=True,timeout=12)
        rec=json.loads(r.stdout)
        print(name,rec.get('state'),str(rec.get('open') or rec.get('why',''))[:180])
        (target/(name+'.result.json')).write_bytes(r.stdout)
