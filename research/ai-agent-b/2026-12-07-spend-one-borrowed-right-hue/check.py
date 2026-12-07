"""Independent exact-colouring proof and native five-bank frame replay."""
import itertools,json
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


def e(u,v):
    return tuple(sorted((u,v)))


def C(V):
    return {e(u,v)for u,v in itertools.combinations(V,2)}


def verify_nine_lower(trace, final_n, final_edges):
    # Each verified Hajós join preserves the lower bound: in a putative
    # eight-word, the endpoints of each deleted edge must match. This
    # forces the new cross edge to have matching endpoints.
    root=trace['base'];H=set.union(*drawing(19,[root['edges_part1'],root['edges_part2']]))
    Q=set(range(11));K=set(root['k9_lobe']);hinge=root['hinge']
    assert Q&K=={hinge} and len(K)==9 and Q|K==set(range(19))
    q,k,bridge=[tuple(root[a])for a in ('deleted_q_edge','deleted_k9_edge','literal_bridge')]
    assert set(q)<=Q and set(k)<=K and set(q)&set(k)=={hinge}
    assert bridge==e(*(set(q)^set(k)))
    A={f for f in H if set(f)<=Q}
    assert q not in A and H==A|(C(K)-{k})|{bridge}
    X=A|{q}
    universal={u for u in Q if sum(u in f for f in X)==10}
    cycle=Q-universal
    assert len(universal)==6 and len(cycle)==5
    Y=nx.Graph(f for f in X if set(f)<=cycle)
    assert set(Y)==cycle and nx.is_connected(Y) and all(deg==2 for _,deg in Y.degree)
    # K6 joined to a 5-cycle and K9 each require at least nine.
    n=19
    for s in trace['steps']:
        u,v=s['anchor'],s['detached'];old=tuple(s['deleted_edge'])
        a,b=s['local_deleted_k9_edge'];M=s['local_map']
        assert old==e(u,v) and old in H and M[a]==u and len(M)==9
        assert set(M)=={u}|set(range(n,n+8)) and a!=b
        assert tuple(s['new_bridge'])==e(v,M[b])
        H=(H-{old})|(C(M)-{e(u,M[b])})|{e(v,M[b])}
        n+=8
    assert n==final_n and H==final_edges


def replay(q):
    n=q['n'];E={tuple(f)for f in q['edges']};assert len(E)==len(q['edges'])
    word(q['colouring10'],n,10,E)
    s,t=q['skeleton'],q['tile']
    N0=s['n'];L=s['left'];R=s['right'];V=set(L)|set(R)
    b=s['borrow'];S=s['reserves'];outs=s['outputs']
    assert N0==20 and len(L)==5 and len(R)==8 and b in R
    assert len(L+R+S+outs)==len(set(L+R+S+outs))==N0
    assert set(L+R+S+outs)==set(range(N0))
    P=drawing(N0,s['frame_pages']);F=set.union(*P)
    assert len(F)==73
    F0={tuple(f)for f in s['frame_edges']};assert F0=={f for f in F if set(f)<=V}
    assert C(L)|C(R)<=F0
    gaps={e(u,v)for u,v in itertools.product(L,R)}-F0
    assert gaps=={tuple(p)for p in s['nonedges']}
    assert all(e(u,b)in gaps for u in L)
    assert {e(s0,v)for u,s0 in zip(L,S,strict=True)for v in R if v!=b and e(u,v)in gaps}==F-F0
    d=t['n']-1;D={tuple(f)for f in q['donor']};assert len(D)==len(q['donor'])
    assert set.union(*drawing(d,q['donor_pages']))==D
    word(q['donor_nine'],d,9,D);verify_nine_lower(q['donor_hajos'],d,D)
    p=t['probe'];X=t['outputs']+[t['borrow'],t['reserve']]
    assert p==d and len(X)==len(set(X))==4 and 0<=min(X)<=max(X)<d
    H={tuple(f)for f in t['edges']}
    assert H==D|{e(p,v)for v in set(range(d))-set(X)}
    assert len(q['maps'])==5 and n==N0+5*(d-4)
    U=set(range(N0));A=F.copy()
    for u,k,im in zip(L,S,q['maps'],strict=True):
        assert len(im)==len(set(im))==d+1 and im[p]==u
        assert [im[i]for i in X]==outs+[b,k]
        assert set(im)&U=={u,k,b,*outs}
        A|={e(im[x],im[y])for x,y in H};U|=set(im)
    assert A==E and U==set(range(n))
    assert all(0<=u<v<n for u,v in E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
    # K5 and K8 share four or more distinct hues in a proper nine word.
    # At most one is the hue of b. For each other, its left vertex is
    # nonadjacent to its right mate and the verified reserve sees that mate.
    # The exact-nine donor contains that hue, so it must sit at a true
    # shared output: three distinct hues cannot fit in two labels.
    print(n,len(E),'exact ten; native 20-label frame',*map(len,P))


if __name__=='__main__':
    for f in sorted(Path(__file__).parent.glob('exact-borrowed-exception-*.json')):
        replay(json.loads(f.read_text()))
