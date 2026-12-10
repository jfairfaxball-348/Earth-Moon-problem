from itertools import product,combinations
import json
from pathlib import Path
from rotation import rotation
def e(u,v):return tuple(sorted((u,v)))
def K(V):return set(combinations(sorted(V),2))
def draw(d):
    L=[set(map(tuple,p))for p in d['pages']]
    assert not L[0]&L[1] and len(L)==2
    for r,p in zip(d['rot'],L,strict=True):
        assert len(r)==d['n'] and all(0<=u<v<d['n']for u,v in p)
        rotation(r,p)
    return L[0]|L[1]
P=json.loads(Path(__file__).with_name('certificate.json').read_text())
D=P['donor'];F=draw(D);V=set(range(11));O={0,6,7};q=11
frame=K(range(6))|{e(u,v)for u,v in product(range(6),range(6,11))}|{e(6+i,6+(i+1)%5)for i in range(5)}
assert D['n']==12 and F==frame|{e(q,u)for u in V-O} and K(O)<=frame
# The K6 join C5 uses exactly nine colours. The q palette is thus
# exactly one of three named hues, which are distinct.
for i,A in enumerate(P['boards']):
    E=draw(A);n=A['n'];assert n==14+i
    assert E&K(range(12))==F
    assert all(set(map(tuple,p)) == {f for f in map(tuple,r) if set(f) <= set(range(12))} for p,r in zip(D["pages"],A["pages"],strict=True))
    flags=[tuple(x)for x in A['compare']]
    assert flags==([(12,13)]if i==0 else [(12,13),(12,14)])
    for p,y in zip(flags,(0,3)):
        assert all(e(q,v)in E for v in p)
        assert {u for u in V if any(e(u,v)in E for v in p)}==V-{y}
    # The hue of any agreeing pair occurs in the 9-coloured donor.
    # Its only unguarded site is the named omission. The readings
    # share physical site 12 and the omitted sites 0 and 3 are adjacent.
    assert e(0,3)in F and len(E)==70+5*i
    want={(s,m)for s in O for m in (range(3)if i else range(2))if not(s==0 and m==1)}
    assert {(int(s),int(m))for s,m in (k.split(',')for k in A['chart_words'])}==want
    for k,w in A['chart_words'].items():
        s,m=map(int,k.split(','))
        assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
        assert w[q]==w[s] and m==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(flags))
        for j,(u,v) in enumerate(flags):
            if w[u]==w[v]:assert w[u]==w[(0,3)[j]]
    print(n,len(E),sorted(want),[len(p)for p in A['pages']])
