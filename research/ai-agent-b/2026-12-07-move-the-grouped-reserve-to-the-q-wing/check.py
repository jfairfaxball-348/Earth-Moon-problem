"""Replay the updated grouped reserves and both scoped geometry cuts."""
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


def pairs(U):
    return {e(u,v)for u,v in itertools.combinations(U,2)}


def audit_old(d,prev):
    z=d['grouped'];B={tuple(f)for f in z['edges']};F={tuple(f)for f in z['template']}
    assert z['n']==82 and len(B)==471 and len(F)==101
    assert z['outputs']==[6,15] and z['reserve']==18 and z['probe']==19
    m=dict(z['maps'][0])
    assert len(m)==len(set(m.values()))==20 and {e(m[u],m[v])for u,v in F}<=B
    K={0,*range(11,19)};Q=set(range(11));p=z['probe']
    G={f for f in F if max(f)<19}
    assert pairs(K)-G=={(0,14)} and G-(pairs(K)|pairs(Q))=={(2,14)}
    assert len({f for f in F if set(f)<=Q|{p}})==59
    # On the sheet containing bridge 2--14 the 12-label Q panel has
    # at least 29 edges. Its cut-vertex cap is 28, so after deleting p
    # it connects 0 to 2 outside the K wing. This restores 0--14 in K9-e.
    d=d['unary'];E={tuple(f)for f in d['edges']};p=d['probe'];Y=d['selectors'];V=set(range(26,44))
    assert d['n']==44 and len(E)==249 and (p,Y,d['output'])==(19,[17,20,21],25)
    assert {f for f in E if max(f)<26}|{e(p,y)for y in Y}==prev
    rim={27,29,30,35,36};bank={19,26,28,31,32,33,34}
    A=(pairs(bank)-{(26,28)})|{e(u,v)for u in bank for v in rim}
    rim_edges={(27,30),(27,36),(29,30),(29,35),(35,36)}
    for r in Y:
        P={e(p if u==r else u,p if v==r else v)for u,v in E if {u,v}<=V|{p,r}}
        assert (p,p) not in P
        assert {f for f in P if set(f)<=rim|bank}==A|rim_edges and len(A|rim_edges)==60
    # Thus a private path exists for each y in at least one sheet, or
    # identifying disconnected probe and selector gives the old core.
    # Contracting the paths at their common root restores literal 26/141.
    W=drawing(44,d['pages']);A0=set.union(*W)
    assert len(A0)==241 and E-A0=={tuple(f)for f in d['missing']} and A0<=E
    word(d['nine'],44,9,A0)


def audit_target(q):
    n=q['n'];E={tuple(f)for f in q['edges']};assert n==82 and len(E)==471
    word(q['colouring10'],n,10,E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
    S=q['skeleton'];P=drawing(16,S['pages']);F=set.union(*P);assert len(F)==66
    left=set(range(4));right=set(range(4,12));R={tuple(f)for f in S['frame']}
    assert pairs(left)|pairs(right)<=R and {f for f in F if max(f)<12}==R
    gaps={tuple(f)for f in S['gaps']}
    assert gaps=={e(u,v)for u in left for v in right}-R
    assert F-R=={e(u+12,v)for u,v in gaps}
    t=q['tile'];D={tuple(f)for f in t['donor']};H={tuple(f)for f in t['edges']}
    assert len(D)==85 and not eight_colour_exists(19,D)
    p=t['probe'];o=t['outputs'];r=t['reserve']
    assert o==[6,15] and r==1 and p==19
    assert H==D|{e(p,u)for u in range(19)if u not in {*o,r}}
    assert len(H)==101 and len({f for f in H if set(f)<=set(range(11))|{p}})==58
    Z={16,17};assert q['shared_outputs']==sorted(Z)
    F.add(e(*Z));V=set(range(18))
    for k,M in enumerate(q['maps']):
        assert len(M)==len(set(M))==20 and set(M)&V=={k,k+12,*Z}
        assert (M[p],M[r],[M[u]for u in o])==(k,k+12,sorted(Z))
        K={e(M[u],M[v])for u,v in H}
        assert not K&F
        V|=set(M); F|=K
    assert F==E and V==set(range(82))
    # In nine colours the K4 and K8 share at least three distinct hues.
    # A shared hue belongs to a cross nonedge and the actual selector
    # edge forbids it at the reserve. The probe excludes it everywhere
    # else in this 9-chromatic donor except the two global output labels.


def main():
    import gzip,base64
    p=Path(__file__).parent
    source=p/'../2026-12-07-rooted-selector-path-transfer/selector-inputs.json.gz.b64'
    d=json.loads(gzip.decompress(base64.b64decode(source.read_text())))
    prev={tuple(f)for f in next(x for x in d if x['name']=='shared-141')['edges']}
    audit_old(json.loads((p/'old-geometry-audit.json').read_text()),prev)
    audit_target(json.loads((p/'new-82-471.json').read_text()))
    print('Closed both named old topologies and verified the new exact 82/471 target on the real skeleton.')


if __name__=='__main__':main()
