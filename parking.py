"""Reproduce the Fee cap regression and a superficially successful repair."""
from pathlib import Path
import re, shutil, subprocess, sys, time
from accounting import Ledger, require, now

def run(out):
    log=Ledger(out)
    src=Path(__file__).resolve().parent/'fixtures/parking'
    original=(src/'fee.py').read_bytes()
    defect=original.replace(b'min(charge, 2000)',b'min(charge, 2001)')
    partial=original.replace(b'150 *',b'151 *')
    require(len({original,defect,partial})==3,'injector missed')
    jobs=[]
    for name,body in [('clean',original),('cap',defect),('partial',partial),('restored',original)]:
        dest=log.folder/name
        shutil.copytree(src,dest,ignore=shutil.ignore_patterns('__pycache__'))
        (dest/'fee.py').write_bytes(body)
        start=time.monotonic()
        proc=subprocess.run([sys.executable,'-B','-m','unittest','discover'],cwd=dest,
                            capture_output=True,timeout=30,text=True)
        took=(time.monotonic()-start)*1000
        text=proc.stdout+proc.stderr
        (dest/'observations.txt').write_text(text,encoding='utf8')
        reds=re.findall(r'^FAIL: (.*)$',text,re.M)
        total=int(re.search(r'Ran (\d+) tests',text)[1])
        good=total>0 and 'ERROR:' not in text and 'skipped=' not in text
        if name in ('clean','restored'):
            good &= proc.returncode==0 and not reds and text.strip().endswith('OK')
        else:
            good &= proc.returncode==1 and bool(reds)
            if name=='cap':good &= '2001' in text and '2000' in text
            else:good &= bool(set(reds)-set(jobs[-1]['red_ids'])) and '2001' not in text
        if jobs:good &= jobs[0]['tests']==total
        outcome='pass' if good else 'fail'
        jobs.append(dict(ticket=name,tests=total,red_ids=reds,outcome=outcome))
        log.append(dict(event_id=name,kind='mechanical',actor='battery',operator=name,target='Fee',
                        input_tokens=0,output_tokens=0,outcome=outcome,duration_ms=took))
    log.close(jobs)
    return int(any(j['outcome']!='pass' for j in jobs))

if __name__=='__main__':raise SystemExit(run(Path(sys.argv[1])))
