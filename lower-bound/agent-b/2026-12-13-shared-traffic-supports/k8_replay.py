"""Check a real K8-sharing old body and its controllable fifth readers."""
from pathlib import Path
from itertools import combinations,product
from replay_four_ref_lib import e,geometry,proper
import json,gzip,base64
D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('cert.b64').read_bytes())))
base=geometry(D['bank'][0])
for d in D['bank']:
    E=geometry(d);n=d['n'];H=d['hubs'];R=d['rim'];C=d['refs'];O=set(H+R)
    assert len(H)==6 and len(R)==5 and len(O)==11 and set(C)|O==set(range(n))
    F0={e(u,v)for u,v in combinations(H,2)}|{e(u,v)for u,v in product(H,R)}
    rim={x for x in E if set(x)<=set(R)}
    assert {x for x in E if set(x)<=O}==F0|rim and len(rim)==5 and all(sum(v in x for x in rim)==2 for v in R)
    X=set(C[:4])|{h for h in H if all(e(h,c)in base for c in C[:4])}
    assert len(X)==8 and {e(u,v)for u,v in combinations(sorted(X),2)}<=base<=E
    modes={}
    for w in product(range(6,9),repeat=5):
        if tuple(dict.fromkeys(w))!=(6,7,8):continue
        Y=dict(zip(R,w))|dict(zip(H,range(6)))
        if any(Y[u]==Y[v]for u,v in rim):continue
        L=[set(range(9))-{Y[q]for q in O if e(c,q)in E}for c in C]
        for t in product(*[sorted(q)for q in L]):
            Z=Y|dict(zip(C,t));w0=[Z[i]for i in range(n)]
            if any(w0[u]==w0[v]for u,v in E):continue
            proper(w0,n,E);k=''.join(str(int(Z[c]>=6))for c in C);modes.setdefault(k,w0)
    assert set(modes)==set(d['profiles']) and modes
    assert all(2<=s[:4].count('1')<=3 for s in modes)
    if n==15:assert len(modes)==10
    print('Native actual K8+Sulanke;',n,len(E),'traffic modes',len(modes), 'min warm', min(s.count('1')for s in modes))
