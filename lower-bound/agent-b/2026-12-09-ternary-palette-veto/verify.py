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

from itertools import combinations,product
if __name__=='__main__':
    A,B,C=json.loads(Path(__file__).with_name('certificate.json').read_text())
    X,Y,Z=map(replay,(A,B,C))
    assert [C['n'],sum(map(len,Z))]==[30,127]
    F=X[0]|X[1];G=list(map(tuple,A['guards']));H=set(A['panel'])
    K=set(combinations(sorted(H),2));skin=set(G)
    N={v:{u for u in range(14) if e(u,v) in F and u not in H}for v in H}
    assert F==K|skin|{e(v,u)for v in H for u in N[v]}
    assert set(map(lambda s:tuple(sorted(s)),N.values()))==skin
    # Full root spectrum under canonical hue relabelling: every arm
    # leaves 7 hues, and union sees >=8 exactly if palettes differ.
    # Hall for the private K8 then gives the claimed exact ternary veto.
    Q=Y[0]|Y[1];g,h=list(map(tuple,B['guards']))
    J=sorted(set(range(10))-set(g)-set(h))
    assert Q==set(combinations(J,2))|{g,h}|{e(x,y)for x,y in product(J,g+h)}
    # The overlap arm is a K6 with every guard hue excluded; its exact
    # compatibility is intersection of the unordered two-hue palettes.
    R=X[0].copy(),X[1].copy()
    S=set(range(14))
    for j,mp in enumerate(C['maps']):
        M={int(k):v for k,v in mp.items()}
        assert S&set(M.values())==set(A['guards'][2*j])
        assert set(M)==set(range(10)) and len(set(M.values()))==10
        assert e(M[g[0]],M[g[1]])==tuple(A['guards'][2*j])
        assert e(M[h[0]],M[h[1]])==tuple(C['outer'][j])
        S.update(M.values())
        for i in (0,1):
            R[i].update({e(M[x],M[y])for x,y in Y[i]if (x,y)!=g})
    assert R==tuple(Z) and S==set(range(30))
    for D,P in zip([A,B,C],[X,Y,Z]):
        w=solve(D['n'],P[0]|P[1],[],[])
        assert w and proper(P[0]|P[1],w)
        print(D['n'],sum(map(len,P)),list(map(len,P)),'proper9 and both shadow rotations')
