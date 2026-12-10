from pathlib import Path
from itertools import combinations,product
import json,subprocess,sys
from rotation import rotation,e

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent/'2026-12-10-two-name-spare-readout'
if not PARENT.exists():PARENT=HERE.parent/'native-two-name-readout-package'
subprocess.run([sys.executable,str(PARENT/'verify.py')],check=True)
B=json.loads((PARENT/'certificate.json').read_text());D=json.loads((HERE/'certificate.json').read_text());C=D['cell']
def read(d):
    P=[set(map(tuple,p))for p in d['pages']]
    assert not P[0]&P[1]
    for p,r in zip(P,d['rot'],strict=True):
        assert len(r)==d['n'];rotation(r,p)
    return P
P0=read(B);T=read(C);F=T[0]|T[1]
assert len(F)==52
U=set(C['authority']);wells=C['wells']
assert len(U)==7 and wells==[6,12] and set(combinations(sorted(U),2))<=F
assert all(e(u,v)in F for u in U for v in wells)
assert C['inputs']==[[8,9],[10,11]]
assert all(e(a,u)in F or e(b,u)in F for (a,b),z in zip(C['inputs'],wells,strict=True)for u in U|{z})
assert C['inrail']==[8,10] and C['outrail']==[8,6] and {(8,10),(6,8)}<=F
for h,r in enumerate(C['ghost']):
    rotation(r,T[h]|{(8,10),(6,8)})
# Each active pair excludes the seven authority colours and that pair's
# well. The two selected sites are different by an actual edge. With
# both active, well 6 takes the actual selected-site colour of 10.
assert set(C['words'])==set('0123')
for s,w in C['words'].items():
    assert len(w)==13 and all(w[a]!=w[b]for a,b in F)
    assert int(s)==sum((w[a]==w[b])<<i for i,(a,b)in enumerate(C['inputs']))
    if int(s)==3:assert w[6]==w[10]
assert D['start']==B['rail']==[2,15]
rail=D['start'];P=[set(p)for p in P0];maps=[];used=set(range(24))
for j,K in enumerate(D['stages']):
    M={int(u):v for u,v in K['map'].items()};maps.append(M)
    assert set(M)==set(range(13)) and len(set(M.values()))==13
    assert set(M.values())&used==set(rail)
    used.update(M.values())
    assert [M[u]for u in C['inrail']]==K['input']==rail[::1-2*(j%2)]
    output=[M[u]for u in C['outrail']][::1-2*(j%2)]
    assert output==K['output']
    Q=[p|{e(M[a],M[b])for a,b in t}for p,t in zip(P,T,strict=True)]
    both=Q[0]&Q[1];assert both<= {e(*rail)}
    Q[1]-=both
    P=Q;rail=output
assert used==set(range(57)) and D['out']==rail==[41,52]
assert read(D)==P and list(map(len,P))==[128,142]
for p,g in zip(P,D['ghost'],strict=True):rotation(g,p|{e(*rail)})
F=P[0]|P[1];E0=P0[0]|P0[1]
for s,w0 in D['both_seed_words'].items():
    assert len(w0)==24 and set(w0)==set(range(9)) and all(w0[a]!=w0[b]for a,b in E0)
    assert int(s)==(w0[11]==w0[13])
    if int(s):assert w0[2] not in {w0[x]for x in B['K']}
    for zs in product(range(4),repeat=len(maps)):
        w=list(w0)+[-1]*33
        for z,M in zip(zs,maps,strict=True):
            v=C['words'][str(z)]
            # The actual input rail ensures two distinct prescribed hues.
            f={v[k]:w[M[k]]for k in C['inrail']}
            assert len(f)==len(set(f.values()))==2
            f.update(zip(sorted(set(range(9))-f.keys()),sorted(set(range(9))-set(f.values())),strict=True))
            for k,u in M.items():
                if w[u]!=-1:assert w[u]==f[v[k]]
                else:w[u]=f[v[k]]
        assert len(w)==57 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in F)
        if zs==(3,)*len(maps):assert [w[u]for u in rail]==[w[u]for u in D['start']]
print('57/270 exact nine, 128 modes, actual ordered two-hue rail arrives at two new vertices')
