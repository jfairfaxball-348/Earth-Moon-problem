"""Replay exact ten and actual guard seats in a frame whose gaps overlap."""
import itertools
import json
from pathlib import Path
import networkx as nx


def drawing(n, edge_pages):
    pages = [{tuple(f) for f in W} for W in edge_pages]
    assert all(len(W) == len(raw) for W, raw in zip(pages, edge_pages))
    assert not pages[0] & pages[1]
    for W in pages:
        assert all(0 <= u < v < n for u, v in W)
        G = nx.Graph(sorted(W))
        G.add_nodes_from(range(n))
        assert nx.check_planarity(G)[0]
    return pages


def word(c, n, k, edges):
    assert len(c) == n and all(type(u) is int and 0 <= u < k for u in c)
    assert all(c[u] != c[v] for u, v in edges)


def eight_colour_exists(n, edges):
    G = nx.Graph(sorted(edges))
    G.add_nodes_from(range(n))
    K = max(nx.find_cliques(G), key=len)
    if len(K) > 8:
        return False
    c = dict(zip(sorted(K), range(8)))
    N = {u: set(G[u]) for u in G}
    def visit():
        if len(c) == n:
            return True
        V = [(u, set(range(8)) - {c[v] for v in N[u] if v in c})
             for u in G if u not in c]
        u, A = min(V, key=lambda p: (len(p[1]), -len(N[p[0]]), p[0]))
        for a in sorted(A):
            c[u] = a
            if visit():
                return True
            del c[u]
        return False
    return visit()


def e(u,v):
    return tuple(sorted((u,v)))


def C(V):
    return {e(u,v)for u,v in itertools.combinations(V,2)}


def compact_donor(D):
    assert len(D)==50
    G=nx.Graph(sorted(D));K={u for u,d in G.degree if d==10}
    assert len(G)==11 and len(K)==6
    J=G.subgraph(set(G)-K)
    assert len(J)==5 and nx.is_connected(J) and all(d==2 for u,d in J.degree)


def replay(z,compact,raw,relaxed=False):
    q=z['target'];N=q['n'];E={tuple(f)for f in q['edges']};J=z['quotient_map']
    F={tuple(f)for f in q['frame']};gaps={tuple(f)for f in q['gaps']}
    assert C(range(10))-F==gaps and len(gaps)==4 and len(F)==41
    assert (N,len(E),z['n'])==((70,405,76) if compact else (78,449,86))
    word(q['colouring10'],N,10,E)
    S=drawing(10,q['frame_pages']);assert set.union(*S)==F
    W=drawing(z['n'],[z['edges_part1'],z['edges_part2']]);H=set.union(*W)
    word(z['colouring9'],z['n'],9,H)
    assert J[:10]==list(range(10)) and set(J)==set(range(N))
    assert len(H)==len(E) and {e(J[u],J[v])for u,v in H}==E
    P={u:[i for i,k in enumerate(J)if k==u]for u in range(N)}
    used=set(range(10));A=F.copy();tested=set()
    for t in q['tiles']:
        I=t['image'];a,b=t['outputs'];p,r=t['ports'];Y=e(I[p],I[r]);O={I[a],I[b]}
        assert Y in gaps-tested and O==set(t['guards']) and O.isdisjoint(Y)
        tested.add(Y);seam=e(*O)
        assert seam in F and len(I)==len(set(I)) and set(I)&used==O|set(Y)
        assert all(any(e(u,v)in F for u in Y)for v in O)
        cols=[e(u,v)for u,v in itertools.product(Y,O)]
        U=drawing(len(I),t['tile_pages']);V=set.union(*U)
        D={tuple(f)for f in t['donor']};X=set(range(len(I)))-{p,r}
        assert V==D|{f for f in V if set(f)&{p,r}} and Y not in F
        assert {v for f in V-D for v in f if v not in (p,r)}==X-{a,b}
        proj={e(I[u],I[v])for u,v in V}
        if t.get('kind')=='native_compact':
            assert compact and len(V)==59 and Y==(0,1) and len(I)==13
            compact_donor(D)
            assert A&proj=={seam} and all(f in F for f in cols)
            assert all(len(P[k])==1 for k in Y)
            assert all(not any(t0 in f for f in S[j])for j,t0 in enumerate(Y))
            assert [len(B)for B in U]==[30,29]
            assert [len([f for f in B if (11 if j==1 else 12) in f])for j,B in enumerate(U)]==[0,0]
            expected=[{e(12 if j==1 and u==11 else u,12 if j==1 and v==11 else v)for u,v in B}
                      for j,B in enumerate(drawing_raw(raw))]
            assert U[0]==expected[0] and U[1]|{e(a,b)}==expected[1]
            def phys(v):
                return v if v<10 else P[v][0]
            assert all(e(phys(I[u]),phys(I[v])) in W[j]for j in (0,1)for u,v in U[j])
        else:
            assert len(V)==102 and len(D)==85 and not eight_colour_exists(19,D) and not A&proj
            assert a<11<b or b<11<a
            if not compact or relaxed:
                miss=[f for f in cols if f not in F]
                assert len(miss)==1 and I[min(a,b)] in miss[0]
                Q={I[u]for u in list(range(11))+[p,r]}
                assert len(Q)==13 and sum(set(f)<=Q for f in E)==60
            else:assert all(f in F for f in cols)
            for f in V:
                if set(f)&{a,b}:
                    u,v=f; u,v=(u,v)if u in (a,b)else(v,u)
                    assert I[u]<10 and len(P[I[v]])==1 and e(I[u],P[I[v]][0])in H
        A|=proj;used|=set(I)
    assert A==E and used==set(range(N)) and tested==gaps
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
    # Any nine-word repeats a colour on a missing centre pair. On that
    # tile both actual guards exclude the colour, as do the covered
    # private labels, contradicting the verified nine-chromatic donor.
    print(N,len(E),'exact ten; planar lift',z['n'],*map(len,W))


def drawing_raw(raw):
    Q=[set(map(tuple,W))for W in raw['charts']];assert Q[0]&Q[1]=={tuple(raw['seam'])}
    assert all(len(W)==30 and nx.check_planarity(nx.Graph(sorted(W)))[0]for W in Q)
    return Q


if __name__=='__main__':
    D=Path(__file__).parent
    raw=json.loads((D/'compact-double-seam.json').read_text())
    z=json.loads((D/'actual-repaired-compact-70-at-76.json').read_text())
    replay(z,True,raw,True)
    E={tuple(f)for f in z['target']['edges']}
    G=nx.Graph(sorted(E))
    assert min(len(set(G[u])&set(G[v]))for u,v in E)>=2
    for t in z['target']['tiles']:
        if t.get('kind')=='native_compact':
            continue
        a,b,c=[tuple(t['repair'][key])for key in ('add','delete','bridge')]
        D1={tuple(f)for f in t['donor']}
        assert (a,b,c)==((2,12),(0,12),(2,14))
        assert a in D1 and b not in D1 and c in D1
        K={0,*range(11,19)};Q=set(range(11))
        assert D1&{e(u,v)for u,v in itertools.combinations(K,2)}==C(K)-{(0,12),(0,14)}
        # An eight-word on the Q wing must make 0 and 2
        # equal: restoring (0,2) makes a K6 joined to a C5.
        # The real moved spoke and unchanged bridge then
        # restore both missing edges of the K9 wing.
        D0=(D1&C(Q))|{(0,2)}
        compact_donor(D0)
    print('Every exact target edge has at least two common neighbours.')
