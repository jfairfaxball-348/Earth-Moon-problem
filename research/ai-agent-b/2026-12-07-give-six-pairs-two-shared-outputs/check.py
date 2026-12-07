"""Replay the exact six-pair construction and older output-route cuts."""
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


def edge(u,v):
    return tuple(sorted((u,v)))


def clique(A):
    return {edge(u,v) for u,v in itertools.combinations(A,2)}


def old_route(q):
    n = q['n']
    E = {tuple(f) for f in q['edges']}
    F = {tuple(f) for f in q['frame']}
    gaps = [tuple(f) for f in q['gaps']]
    assert n == 84 and len(E) == 463 and len(F) == 51 and len(gaps)==4
    assert clique(range(11))-F == set(gaps) and len(set().union(*map(set,gaps)))==8
    z=q['shared_output'];V=set(range(11))
    assert z==11 and F=={f for f in E if set(f)<=V}
    word(q['word10'],n,10,E)
    S=set();T=F.copy()
    for gap, m in zip(gaps,q['modules']):
        J={int(u):v for u,v in m['image'].items()}
        p,r=m['input'];h=m['output']
        assert set(J)==set(range(21)) and len(set(J.values()))==21
        assert J[h]==z and edge(J[p],J[r])==gap
        D={edge(J[a],J[b])for a,b in m['edges']}
        assert D<=E
        T|=D
        W=set(J.values())-set(gap)-{z}
        assert not W&(S|V)
        S|=W
        # Restrict, delete output, and identify probes (if both pages keep
        # them disconnected). The folded Q wing equals the saturated core.
        Q={edge(a if a != r else p,b if b != r else p)
           for a,b in m['edges'] if set((a,b))<=set(range(11))|{p,r}}
        R={1,3,4,9,10}; B=(set(range(11))|{p})-R
        assert h not in R|B and (p,p) not in Q
        expected=(clique(B)-{(0,2)})|{edge(a,b)for a in R for b in B}
        expected|={(1,4),(3,4),(3,9),(9,10),(1,10)}
        assert Q==expected and len(Q)==60
    assert T==E
    # Thus in any planar split every arm gives a return path in at least
    # one sheet outside the output. Two distinct arms suffice: paths
    # internally disjoint, their edge contractions fill two frame gaps.
    for a,b in itertools.combinations(gaps,2):
        missing=set(gaps)-{a,b}
        R=[d[0]for d in missing]
        assert clique(V-set(R))<=F|{a,b} and len(V-set(R))==9


def new_target(q):
    n=q['n'];F=drawing(12,q['frame']);R=set.union(*F)
    gaps=[tuple(f)for f in q['gaps']]
    assert len(R)==60 and len(gaps)==6 and set(gaps)==clique(range(12))-R
    assert set().union(*map(set,gaps))==set(range(12))
    U=set(range(14));shared=q['shared_outputs'];assert shared==[12,13]
    E={tuple(f)for f in q['edges']};assert n==116 and len(E)==672
    word(q['colouring10'],n,10,E)
    P=R.copy()
    for f,m in zip(gaps,q['modules']):
        D=drawing(m['n'],m['pages']);F0=set.union(*D);p,r=m['inputs'];a,b=m['outputs'];J=m['image']
        assert len(J)==21 and len(set(J))==21
        assert (J[p],J[r])==f and [J[a],J[b]]==shared
        assert P.isdisjoint(edge(J[i],J[j])for i,j in F0)
        P.update(edge(J[i],J[j])for i,j in F0)
        assert set(J)&U=={*f,*shared}
        U.update(J)
        old={tuple(t)for t in m['donor']}
        assert old=={t for t in F0 if not set(t)&{p,r}}
        assert len(old)==85 and not eight_colour_exists(19,old)
        assert len(F0)==102 and p==19 and r==20
        assert {i for i,j in F0 if j in (p,r)}==set(range(19))-{a,b}
        assert a<11<=b and edge(a,b)not in F0
        word(m['word'],21,10,F0)
        assert all(m['word'][i]==q['colouring10'][J[i]] for i in range(21))
    assert U==set(range(n)) and P==E
    G=nx.Graph(sorted(E))
    assert max(map(len,nx.find_cliques(G)))==q['clique_number']==8
    # Any nine-word of the frame collapses at least three distinct pairs;
    # these collapsed hues are distinct. Each associated exact-nine
    # donor can put its common input hue only on one of the two outputs.
    # Two common physical output labels can't hold three distinct hues.


def closed_saturated_variant(q):
    for m in q['modules']:
        Q=set(range(11));K={0}|set(range(11,19));p,r=m['inputs']
        D={tuple(t)for t in m['donor']}
        F={tuple(t)for W in m['pages']for t in W}
        bridge,=D-(clique(Q)|clique(K));x,y=bridge
        assert x in Q-{0} and y in K-{0}
        assert clique(K)-D=={edge(0,y)}
        B={edge(p if a==r else a,p if b==r else b)
           for a,b in F if {a,b}<=Q|{p,r}}
        assert len(B)==59 and (p,p) not in B
        # If a biplanar split of the 116 target existed, each layer of its
        # saturated 12/60 frame would have 30 edges. Any p--r route through
        # one arm would fill its missing gap in that layer by contraction.
        # Thus p,r would be disconnected in both restricted arm layers.
        # Identifying them would give a true local 20/102 near-cone.
        # Each 12-label Q wing layer then has >=29 of its 59 edges. A
        # simple planar 12-vertex graph with a cut vertex has <=28
        # edges, so 0 and x connect away from the identified probe in
        # the layer of bridge xy. This restores 0--y in the K9-e wing
        # via contraction, restoring K9, contradiction.


def two_hub_target(q):
    a=q['template']
    q['modules']=[{**a,**m}for m in q['modules']]
    F=drawing(12,q['frame']);K=set.union(*F)
    assert list(map(len,F))==[28,12] and len(K)==40
    cliques=q['cliques'];assert cliques==[list(range(6)),list(range(6,12))]
    assert all(clique(t)<=K for t in cliques)
    gaps=[tuple(t)for t in q['gaps']]
    assert len(gaps)==26 and set(gaps)==clique(range(12))-K
    R={edge(v,h)for v in range(12)for h in (12,13)}
    assert R=={tuple(f)for f in q['frame_hub_marker_edges']}
    assert nx.check_planarity(nx.Graph(sorted(F[1]|R)))[0]
    D=drawing(a['n'],a['pages']);E=set.union(*D)
    p,r=a['inputs'];h,k=a['outputs']
    B={f for f in E if not set(f)&{p,r}}
    assert a['n']==21 and p==19 and r==20 and h<11<=k
    assert len(E)==102 and len(B)==85 and B=={tuple(f)for f in a['donor']}
    assert edge(h,k)not in E and not eight_colour_exists(19,B)
    assert {u for u,v in E if v in (p,r)}==set(range(19))-{h,k}
    seen=set(range(14));A=set(K)
    for (u,v),m in zip(gaps,q['modules'],strict=True):
        J=m['image']
        assert len(J)==len(set(J))==21 and set(J)&seen=={u,v,12,13}
        assert (J[p],J[r],J[h],J[k])==(u,v,12,13)
        word(m['word'],21,10,E)
        assert all(m['word'][i]==q['colouring10'][J[i]]for i in range(21))
        Y={edge(J[i],J[j])for i,j in E}
        assert not A&Y
        A|=Y;seen|=set(J)
    assert q['n']==456 and seen==set(range(456)) and len(A)==2692
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(A)))))==8
    word(q['colouring10'],456,10,A)
    # Two six-cliques use palettes with at least three common hues in
    # any nine-word. All common hues occur at nonedges belonging to
    # distinct arms. Those arms force three hues into two actual labels.
    q['edges']=A


def density(q):
    """Exact maximum of e(S)-6|S| on at least three labels."""
    tab=[];cache={}
    for m in q['modules']:
        key=(repr(m['pages']),tuple(m['inputs']+m['outputs']))
        if key in cache:
            tab.append(cache[key]);continue
        B=m['inputs']+m['outputs'];V=sorted(set(range(21))-set(B))
        G=nx.Graph(f for U in m['pages'] for f in U)
        bits=[sum(1<<j for j,v in enumerate(V)if v in G[u])for u in V]
        inc=[[int(b in G[u])for u in V]for b in B]
        group=[]
        for bm in range(16):
            w=[sum(row[i]for k,row in enumerate(inc)if bm>>k&1)-6 for i in range(17)]
            val=[0]*(1<<17);max0=[0,-10000,-10000,-10000]
            for mask in range(1,1<<17):
                base=mask&-mask;i=base.bit_length()-1;x=mask-base
                score=val[x]+w[i]+(bits[i]&x).bit_count()
                val[mask]=score;s=min(3,mask.bit_count())
                if score>max0[s]:max0[s]=score
            group.append(max0)
        tab.append(group);cache[key]=group
    L=set().union(*[{tuple(f)for f in W}for W in q['frame']])
    opt=-10000
    for x in range(1<<14):
        sz=x.bit_count()
        P=[-10000]*4
        P[min(3,sz)]=sum(1 for u,v in L if x>>u&1 and x>>v&1)-6*sz
        for tab0,m in zip(tab,q['modules']):
            J=m['image'];bm=sum(1<<i for i,u in enumerate(m['inputs']+m['outputs'])if x>>J[u]&1)
            v=tab0[bm];W=[-10000]*4
            for a,b in itertools.product(range(4),repeat=2):
                i=min(3,a+b);W[i]=max(W[i],P[a]+v[b])
            P=W
        opt=max(opt,P[3])
    return opt


def main():
    import sys
    w=Path(__file__).parent
    old=json.loads((w/'old-84-463-route-audit.json').read_text())
    new=json.loads((w/'exact-116-672.json').read_text())
    old_route(old)
    new_target(new)
    closed_saturated_variant(new)
    live=json.loads((w/'live-two-hub-456-2692.json').read_text())
    two_hub_target(live)
    if '--density' in sys.argv:
        print('exact induced Euler scores:',density(new),density(live))
    print('Replayed both scoped route obstructions and the exact 456/2692 target; its full split remains open.')


if __name__ == '__main__':
    main()
