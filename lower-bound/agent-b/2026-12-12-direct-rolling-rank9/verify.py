from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import edge,verify_pages
D=Path(__file__).parent
d=json.loads((D/'donors.json').read_text());s=d['seed']
K=lambda X:set(combinations(sorted(X),2))
J=lambda X,Y:{edge(a,b)for a,b in product(X,Y)}
C=lambda W:{edge(a,b)for a,b in zip(W,W[1:]+W[:1])}
P0=[set(map(tuple,Q))for Q in s['pages']];U0=set(range(11));B0=K(range(6))|J(range(6),range(6,11))|C(list(range(6,11)))
assert P0[0]|P0[1]==B0 and not P0[0]&P0[1]
def cliques(U,E,k):
    A={u:{x for x in U-{u}if edge(u,x)in E}for u in U}
    def visit(L,S):
        if len(S)==k:yield set(S);return
        for i,u in enumerate(L):
            if len(L)-i<k-len(S):break
            yield from visit([v for v in L[i+1:]if v in A[u]],S+[u])
    return list(visit(sorted(U),[]))
def mixed(P,U,h):
    C=cliques(U,P[0]|P[1],8)
    assert C and all(h in T and all(any(edge(h,u)in Q for u in T-{h})for Q in P)for T in C)
for a in d['donors']:
    U=U0.copy();P=[Q.copy()for Q in P0];h=s['hinge'];mixed(P,U,h)
    for j,t in enumerate(a['steps']):
        x,y=t['split'];W=set(t['block']);Q=[set(map(tuple,B))for B in t['tile_pages']]
        assert x==h==t['old_hinge'] and y in W-U and W&U=={h} and not Q[0]&Q[1]
        S=[{edge(y if u==h and i else u,y if v==h and i else v)for u,v in P[i]}for i in (0,1)]
        P=[S[i]|Q[i]for i in (0,1)];U|=W;assert not P[0]&P[1]
        if t.get('cap'):
            M={int(k):v for k,v in t['tile_map'].items()}
            assert set(M)==U0 and set(M.values())==W and {M[0],M[1]}=={x,y}
            assert Q[0]|Q[1]=={edge(M[u],M[v])for u,v in B0-{(0,1)}}
            assert j==len(a['steps'])-1 and not cliques(U,P[0]|P[1],8)
        else:
            assert len(W)==9 and Q[0]|Q[1]==K(W)-{edge(x,y)}
            h=t['new_hinge'];assert h in W-{x,y}
            mixed(P,U,h)
    assert U==set(a['vertices'])==set(range(a['n'])) and P==verify_pages(a)
    m=sum(map(len,P));k=len(a['steps'])-1
    assert (a['n'],m)==(21+8*k,99+35*k)
    w=a['word9'];assert len(w)==len(U)and set(w)==set(range(9))and all(w[u]!=w[v]for Q in P for u,v in Q)
    maximum=max(sum(v in e for Q in P for e in Q)for v in U)
    assert maximum<len(U)-1 and (not k or maximum<=16)
    print(f'{len(U)}/{m}: two planar layers, K8-free, no universal site, max degree {maximum}')
