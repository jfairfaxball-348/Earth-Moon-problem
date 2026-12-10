from pathlib import Path
import json
from itertools import combinations
from rotation import e, rotation
from verify import E, D as bank

D=json.loads(Path(__file__).with_name('well-readout.json').read_text())
H=D['readout'];F=E(H);G=F[0]|F[1];B=E(bank);B0=B[0]|B[1]
A=H['source'];P=[set(map(tuple,p))for p in H['source_pages']]
S=P[0]|P[1]
assert len(S)==56 and len(P[0]&P[1])==0
assert S=={tuple(f)for p in A['pages']for f in p}
authority=set(A['authority']);wells=A['wells'];assert len(authority)==7
assert set(combinations(sorted(authority),2))<=S
assert all(e(u,v)in S for u in wells for v in authority)
assert e(*wells)not in S
assert (8,10) in S
for u,v,w in ((8,9,wells[0]),(10,11,wells[1])):
    assert all(e(u,z)in S or e(v,z)in S for z in authority|{w})
# This forces each active pair to avoid its private well and all seven
# authority hues. The selected rail is an edge, so dual activation
# gives the other selected colour at each well.
M={int(u):v for u,v in H['map'].items()}
assert len(M)==13 and set(M)==set(range(13)) and len(set(M.values()))==13
assert set(M.values())&set(range(24))=={2,15}
assert (M[8],M[10])==(2,15)
assert H['wells']==[30,34]
assert H['wells']==[M[u]for u in wells]
assert G==B0|{e(M[u],M[v])for u,v in S} and H['n']==35 and len(G)==172
Q=D['leaf'];U=E(Q);V=U[0]|U[1]
assert Q['n']==36 and V==G|{(34,35)} and len(V)==173
for r,p in zip(Q['ghost'],U,strict=True):
    rotation(r,p|{(2,35)})
assert H['ports']==[[11,13],[2,32],[15,33]]
assert Q['ports']==H['ports']+[[2,35]]
for C,K,modes in ((H,G,set(range(8))),(Q,V,set(range(16))-{14,15})):
    assert set(map(int,C['words']))==modes
    for k,w in C['words'].items():
        k=int(k)
        assert len(w)==C['n'] and set(w)==set(range(9))
        assert all(w[u]!=w[v]for u,v in K)
        assert k==sum((w[u]==w[v])<<j for j,(u,v) in enumerate(C['ports']))
        if k&6==6:assert (w[30],w[34])==(w[15],w[2])
        if k&7==7:assert w[2] not in {w[u]for u in bank['K']}
print('exact-nine shared wells, 8 masks; open leaf comparison, 14 masks')
