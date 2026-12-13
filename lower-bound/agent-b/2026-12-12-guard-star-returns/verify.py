"""Literal check of the 59/307 conditional guard return obstruction."""
from itertools import combinations
from pathlib import Path
from rotation_replay import edge,verify_pages
import json
D=json.loads(Path(__file__).with_name('labelled.json').read_text())
F={tuple(e)for e in D['edges']}
K=lambda U:set(combinations(sorted(U),2))
assert D['n']==59 and len(F)==307 and all(0<=a<b<59 for a,b in F)
w=D['word10'];assert set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in F)
front=D['front'];A,B=verify_pages(front);assert A|B==set(map(tuple,front['edges'])) and (front['n'],len(A|B))==(37,165)
H={tuple(e)for e in D['authority_template']};missing=K(range(11))-H
U={v for e in missing for v in e}
assert len(U)==len(missing)==5 and all(sum(x in e for e in missing)==2 for x in U)
x=front['root'];tip=[]
for t in D['authorities']:
    p,q,r=t['probes'];g=t['guard'];M=set(t['marks'])
    R=dict(t['old']);V=set(R.values())
    assert R[0]==x and len(V)==11 and F&K(V)=={edge(R[a],R[b])for a,b in H}
    missed={R[i]for i in t['miss']}
    assert len(missed)==2 and x not in missed and F&{edge(p,u)for u in V}=={edge(p,u)for u in V-missed}
    assert len(F&K(V|{p}))==59
    assert {edge(y,z)for y in missed for z in (q,r)}<=F
    C={a for a in M if edge(g,a)in F}
    assert len(C)==5 and K(C)<=F
    live=[v for v in (p,q,r)if edge(x,v)not in A|B];assert len(live)==1
    tip+=live
    assert all(edge(v,u)in F for v in (x,p,q,r)for u in M)
    assert {edge(g,v)for v in (x,p,q,r)}<=F and edge(q,r)in F
    W=C|{p,q,r,g}
    assert len(W)==9 and W.isdisjoint(V)
    assert K(W)-F=={edge(p,q),edge(p,r)}
    for t0 in (q,r):
        assert all(edge(v,p)in F or edge(v,t0)in F for v in V)
        # The identified p=t0 graph contains the full 12/61 cone.
        assert len(H)+len(V)==61>6*(len(V)+1)-12
    print('old authority',sorted(V|{p}),'literal K9-minus-star',sorted(K(W)-F),'frame',sorted(W))
assert edge(*tip)==tuple(front['chosen_compare']) and edge(*tip)in F
print('Both literal K9-minus-star frames obtain all their missing edges by private returns in any proposed full split.')
