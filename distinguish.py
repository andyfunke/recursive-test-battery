"""Daedalus. Compare all fresh depot histories, then ask for the same next shipment."""
import json
from probe import observe,require,D
from itertools import combinations
slug='cascade10-dispatch'
mods={f.stem:f.read_text(encoding='utf8') for f in (D/'suites'/slug).glob('*.py')}
def display(n):return f'pixels(places(send({n})), pitch(0))'
traces={}
for first in range(25):
    for follow in range(25-first):
        got=observe(mods,display(first)+'; '+display(follow))
        def expected(remaining):return 10*((remaining+3)//4)
        require(got==[expected(24-first),expected(24-first-follow)],(first,follow,got))
        traces[first,follow]=got
pairs=[]
for a,b in combinations(range(25),2):
    for next_ in range(25-b):
        (a0,a1),(b0,b1)=traces[a,next_],traces[b,next_]
        if a0==b0 and a1!=b1:
            pairs.append(dict(sent=[a,b],stock=[24-a,24-b],prior_pixels=a0,next_shipment=next_,next_pixels=[a1,b1]))
report=dict(valid_traces=len(traces),collisions=len(pairs),counterexamples=pairs)
(D/'distinctions.json').write_text(json.dumps(report,indent=2))
print(len(traces),len(pairs),next(x for x in pairs if x['sent']==[4,5] and x['next_shipment']==3))
