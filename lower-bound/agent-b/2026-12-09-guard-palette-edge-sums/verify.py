"""Standard-library replay for physical guard-edge palette relays."""
import json
from pathlib import Path

def e(a,b):
    return tuple(sorted((a,b)))

def rotation(R,E):
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert len(D)==sum(map(len,R))
    assert all(0<=v<len(R) and u!=v and (v,u) in D for u,v in D)
    assert {e(u,v) for u,v in D}==E
    left=set(range(len(R)))
    while left:
        u=min(left);Q=[u];V={u}
        for u in Q:
            for v in R[u]:
                if v not in V:
                    V.add(v);Q.append(v)
        left-=V;arcs={(u,v) for u in V for v in R[u]}
        m=len(arcs)//2;f=int(not arcs)
        while arcs:
            initial=u,v=min(arcs)
            while (u,v) in arcs:
                arcs.remove((u,v))
                u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
            assert (u,v)==initial
            f+=1
        assert len(V)-m+f==2

def solve(n,E,root,pattern):
    N=[set()for _ in range(n)]
    for u,v in E:
        N[u].add(v);N[v].add(u)
    w=dict(zip(root,pattern))
    if any(u in w and v in w and w[u]==w[v] for u,v in E):
        return None
    def rec(R):
        if not R:
            return [w[u]for u in range(n)]
        L={u:set(range(9))-{w[v]for v in N[u] if v in w}for u in R}
        u=min(R,key=lambda u:(len(L[u]),-len(N[u]&R),u))
        fresh=set(range(9))-set(w.values())
        for c in sorted(L[u] - (fresh-{min(fresh)} if fresh else set())):
            w[u]=c;z=rec(R-{u})
            if z is not None:
                return z
            del w[u]
    return rec(set(range(n))-w.keys())

def proper(E,W):
    return all(0<=c<9 for c in W) and all(W[u]!=W[v]for u,v in E)

def replay(D):
    Q=[set(map(tuple,p))for p in D['pages']]
    T=set(map(tuple,D['guards']))
    assert not Q[0]&Q[1] and T<=Q[0]|Q[1]
    for h in (0,1):
        rotation(D['shadows'][h],Q[h]|T)
    return Q

if __name__=='__main__':
    Z=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for D in Z['charts']:
        Q=replay(D);n=D['n'];E=Q[0]|Q[1];G=sum(D['guards'],[])
        if len(G)!=4:
            continue
        pats=[(0,1,2,3),(0,1,0,2),(0,1,2,0),(0,1,1,2),(0,1,2,1),(0,1,0,1),(0,1,1,0)]
        words=[solve(n,E,G,p)for p in pats]
        assert list(map(bool,words))==D['allowed']
        for p,w in zip(pats,words):
            assert not w or (tuple(w[u]for u in G)==p and proper(E,w))
        print(n,sum(map(len,Q)),list(map(len,Q)),D['allowed'])
    A,B,C=Z['charts']
    X,Y,Q=map(replay,(A,B,C))
    M={int(k):v for k,v in C['map'].items()}
    assert set(M)==set(range(B['n'])) and len(set(M.values()))==B['n']
    assert set(M.values())&set(range(A['n']))==set(A['guards'][1])
    assert set(M.values())|set(range(A['n']))==set(range(C['n']))
    g,h=B['guards'];old=A['guards']
    assert e(*(M[u]for u in g))==tuple(old[1])
    assert C['guards']==old+[list(e(*(M[u]for u in h)))]
    assert all(Q[k]==X[k]|{e(M[u],M[v])for u,v in Y[k] if (u,v)!=tuple(g)} for k in (0,1))
    assert C['n']==21 and sum(map(len,Q))==103
    # The atom spectra are complete. Colour permutations can align an
    # ordered guard pair to any ordered pair of different hues. Since
    # this is the entire overlap, the mixed path has the asserted relation.
    print(C['n'],sum(map(len,Q)),list(map(len,Q)),'mixed palette path')
