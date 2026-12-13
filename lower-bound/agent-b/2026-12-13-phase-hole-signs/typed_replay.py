"""Independent portable check of a native conditional four-way colour OR."""
from itertools import combinations
from pathlib import Path
import gzip,base64,json
from rotcheck import e,planar_rotation
D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('cert.b64').read_bytes())))
def no7(V,F):
    A={u:set()for u in V}
    for u,v in F:A[u].add(v);A[v].add(u)
    K=next(S for S in combinations(sorted(V),7)if all(e(x,y)in F for x,y in combinations(S,2)))
    C=dict(zip(K,range(len(K))))
    def extend(U):
        if not U:return True
        V={u:set(range(7))-{C[v]for v in A[u]&C.keys()}for u in U}
        u=min(U,key=lambda k:(len(V[k]),-len(A[k]),k))
        for x in sorted(V[u]):
            C[u]=x
            if extend(U-{u}):return True
            del C[u]
        return False
    assert not extend(V-C.keys())
for d in D:
    n=d['n'];s=d['source'];m=s['core_n'];old=set(range(m));P=[set(map(tuple,p))for p in s['pages']]
    Q=[set(map(tuple,p))for p in d['pages']];X=d['releases'];G=d['groups'];assert G==s['groups']and len(X)==4
    assert set(sum(G,[]))|old==set(range(n))and not Q[0]&Q[1]
    for h in (0,1):
        planar_rotation(n,Q[h],d['rot'][h])
        remove={e(u,v)for u,v,t in X if t==h}
        assert len(remove)==2 and remove<=P[h] and Q[h]==P[h]-remove
    E=set.union(*Q);F=set.union(*P);res=tuple(d['hold'])
    assert res in E and res==tuple(s['held'])
    assert any(u in G[0]for u in res) and any(u in G[1]for u in res)
    B={p for p in F if set(p)<=old};no7(old,B)
    old8=s['body8'];assert all(0<=u<8 for u in old8)and all(old8[u]!=old8[v]for u,v in B)
    assert len({r for r,p,h in X})==4
    for j,(u,v,owner)in enumerate(X):assert u in old and v in G[j//2]
    for g in G:assert all(sum(e(u,v)in F for v in g)==1 for u in old)
    # Under the two monochromatic groups the real held comparison makes
    # their two colours different. If all four omitted charge comparisons
    # differ, each old site avoids both colours, contradicting no7(old,B).
    assert set(d['mode_words'])==set(map(str,range(1,16)))
    for k,w in d['mode_words'].items():
        assert len(w)==n and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in E)
        assert len({w[u]for u in G[0]})==len({w[u]for u in G[1]})==1
        assert int(k)==sum(1<<i for i,(u,v,h)in enumerate(X)if w[u]==w[v])
    print('Native four-release rank-eight OR',n,len(E),list(map(len,Q)),X,len(d['mode_words']))
