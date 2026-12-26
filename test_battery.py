import json, shutil, unittest, uuid
from pathlib import Path
from accounting import Ledger, summarize, read
from campaign import chain, ROOT

class Battery(unittest.TestCase):
    def setUp(self):
        self.folder=ROOT/'runs'/uuid.uuid4().hex
        self.log=Ledger(self.folder,True)
    def tearDown(self):
        shutil.rmtree(self.folder)

    def test_partial_usage(self):
        row=dict(event_id='first',actor='a',target='node',operator='op',kind='patron',
                 usage_id='call1',input_tokens=10,output_tokens=5,outcome='pass')
        other=dict(row,event_id='second')
        self.assertEqual(summarize([row,other])['tokens']['total'],15)
        with self.assertRaises(ValueError):summarize([row,dict(other,output_tokens=6)])
        with self.assertRaises(ValueError):summarize([row,row])
        report=summarize([row,dict(other,usage_id='call2',input_tokens=None)])
        self.assertIsNone(report['tokens']['total'])
        self.assertEqual(report['tokens']['missing'],1)

    def test_recovery_contract(self):
        script=self.folder/'adapter.py'
        script.write_text("""import sys,json
from pathlib import Path
q=json.loads(Path(sys.argv[1]).read_bytes())
ticket=q['ticket']
ok=q['attempt'] and q['world']!='same'
row=dict(ticket=ticket,event_id='e',kind='mechanical',actor='unit',target='node',
         operator='read',input_tokens=0,output_tokens=0,outcome='pass',
         consumed=q['world']!='missing')
Path('events.jsonl').write_text(json.dumps(row)+'\\n')
Path('result.json').write_text(json.dumps(dict(ticket=ticket,subject=q['subject'],
 outcome='pass' if ok else 'fail',witness_event='e',evidence='receipt',verified=True,
 retry=True,cause='same')))
""")
        for mode,want in [('fixed','pass'),('same','fail'),('missing','hold')]:
            job=dict(ticket=mode,subject='test',world=mode)
            result=chain(job,script,self.folder/mode,self.log)
            self.assertEqual(result['outcome'],want,result)
            self.assertEqual(len(result['attempts']),2,result)
    def test_paired_interaction(self):
        from localrun import run
        for slug in ('cascade03-parcel','cascade05-gallery','cascade09-tickets','cascade10-dispatch'):
            r=run(slug,'AB',self.folder)
            self.assertEqual(r['outcome'],'pass',r)

    def test_samples(self):
        import hashlib
        for row in read(ROOT/'samples/content-manifest.json')['files']:
            path=ROOT/'samples'/row['file']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),row['copy_sha256'])
            if 'source_sha256' in row:
                original=ROOT/'samples/originals'/row['file']
                self.assertEqual(hashlib.sha256((original if original.exists() else path).read_bytes()).hexdigest(),
                                 row['source_sha256'])

    def test_queue(self):
        from campaign import check_inputs
        check_inputs()
        seen=set()
        for j in read(ROOT/'queue.json'):
            self.assertTrue(set(j['requires'])<=seen)
            self.assertNotIn(j['ticket'],seen)
            seen.add(j['ticket'])
        self.assertEqual(len(seen),1494)

    def test_receipt_corruption(self):
        import flight
        self.assertEqual(len(flight.self_test(ROOT/'fixtures/relay')['cases']),6)
