"""Replay each indispensable comparison of the 35/188 control."""
import importlib.util
import json
from pathlib import Path
here=Path(__file__).parent
spec=importlib.util.spec_from_file_location('replay_growth',here/'replay-native-fold-growth.py')
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
d=json.loads((here/'packed-188.json').read_text())
b=json.loads((here/'native-35-185.json').read_text())
E=r.check(d);B=r.check(b)
S=list(map(tuple,d['added']))
assert S==[(17,33),(18,34),(32,34)] and E==B|set(S)
assert list(map(len,d['pages']))==[95,93]
for i,p in enumerate(b['pages']):assert set(map(tuple,p))<=set(map(tuple,d['pages'][i]))
for i,w in enumerate(d['comparison_words']):
    assert r.count(B,w)
    if i<3:
        assert r.count(E,w)==0
        assert [bool(r.count(E-{e},w)) for e in S]==[i==j for j in range(3)]
    else: assert r.count(E,w)
N=[set()for _ in range(35)]
for a,b in E: N[a].add(b);N[b].add(a)
def c(S,k):
    while len(S)>=k:
        a=min(S);S.remove(a)
        if k==1 or c(S&N[a],k-1):return True
    return False
assert not c(set(range(35)),8)
print('verified 35/188, 95+93; three indispensable comparisons; nine-word')
