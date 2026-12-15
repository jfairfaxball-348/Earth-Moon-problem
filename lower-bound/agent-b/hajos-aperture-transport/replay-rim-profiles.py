"""Verify the full normalized pentagon boundary projection in the ladder."""
import json,sys
from itertools import product
A,B=[json.load(open(f,encoding='utf-8')) for f in sys.argv[1:3]]
def canon(w):
    keys=list(dict.fromkeys(w))
    return ''.join(str(keys.index(c)) for c in w)
allkeys={canon(w) for w in product(range(5),repeat=5) if all(w[i]!=w[(i+1)%5] for i in range(5))}
assert len(allkeys)==11 and sum(max(map(int,w))==2 for w in allkeys)==5 and sum(max(map(int,w))==3 for w in allkeys)==5
rim=[0,2,15,20,5];clique=[37,38,39,40]
for i,d in enumerate((A,B)):
    E={tuple(e) for e in d['edges']}
    W=d['rim_profiles'];expected=allkeys-({'01234'}if i else set())
    assert set(W)==expected
    for s,w in W.items():
        assert len(w)==d['n'] and set(w)<=set(range(9)) and all(w[i]!=w[j]for i,j in E)
        assert canon([w[i]for i in rim])==s
    if i:
        assert {(u,41)for u in rim+clique}<=E
        assert set(map(tuple,A['edges']))<=E
print('Exact projected counts: 11 = 5+5+1, then 10 = 5+5.')
