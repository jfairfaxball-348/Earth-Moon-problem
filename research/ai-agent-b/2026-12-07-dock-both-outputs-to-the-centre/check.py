"""Replay both centre guards, the exact colour proof, and the older forced right transfer."""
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


def e(u,v):return tuple(sorted((u,v)))


def clique(A):return {e(u,v)for u,v in itertools.combinations(A,2)}


def eight(V,F):
    A={u:i for i,u in enumerate(sorted(V))}
    return eight_colour_exists(len(A),{e(A[u],A[v])for u,v in F if u in A and v in A})


def main():
    import base64,gzip
    D=Path(__file__).parent
    d=json.loads((D/'literal-77-444.json').read_text());q=d['target']
    source=D/'../2026-12-07-rooted-selector-path-transfer/selector-inputs.json.gz.b64'
    X=json.loads(gzip.decompress(base64.b64decode(source.read_text())))
    prev=next(t for t in X if t['name']=='shared-141')
    old={tuple(f)for f in prev['edges']}
    p=q['probe'];Y=q['menu'];G=q['guards']
    assert (p,Y,G)==(19,[17,20,21],[15,18])
    links={e(p,u)for u in Y}
    C={tuple(f)for f in q['center']}
    assert len(C)==138 and old-C==links and C<old
    assert set.union(*drawing(26,q['center_pages']))==C
    # Independently force a live match at 19 in the old native centre.
    A={2,7,13};L=set(range(14));R=set(range(15,26))
    assert not eight(L,C) and {x for x in L if e(14,x) not in C}==A
    assert not eight(R,old)
    assert all(e(14,x) in C or all(e(a,x) in C for a in A)for x in R)
    # If none of Y matched 19 the trial edges would keep a nine-word.
    # The resulting right 9-chromatic block would avoid the colour of 14.
    assert all(e(p,g) in C for g in G)
    J=q['tile'];L0=drawing(21,J['pages']);tile=set.union(*L0);U=J['inputs'];O=J['outputs']
    DD={tuple(f)for f in J['donor']}
    assert len(DD)==85 and not eight(range(19),DD)
    assert {v for f in tile for v in f if set(f)&set(U) and v not in U}==set(range(19))-set(O)
    assert e(*O) not in tile and e(*G) in C
    # The two output colours are excluded by existing centre contacts.
    # Matching p to any of Y would make that tile's 9-donor avoid p's hue.
    count=C.copy();V=set(range(26))
    for y, M in zip(Y,q['tiles'],strict=True):
        assert len(M)==len(set(M))==21 and set(M)&V=={p,y,*G}
        assert [M[i]for i in U]==[p,y] and [M[i]for i in O]==G
        X0={e(M[u],M[v])for u,v in tile}
        assert not count&X0;count|=X0;V|=set(M)
    E={tuple(f)for f in q['edges']}
    assert V==set(range(77)) and E==count and len(E)==444
    word(q['colouring10'],77,10,E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
    P=drawing(d['n'],[d['edges_part1'],d['edges_part2']]);F=set.union(*P)
    A0=d['quotient_map']
    assert d['n']==83 and list(map(len,P))==[223,221] and len(F)==444
    assert len(A0)==83 and set(A0)==V and {e(A0[u],A0[v])for u,v in F}==E
    assert all(A0.count(a)==1 for a in G)
    word(d['colouring9'],83,9,F)
    # Revisit the 54-label bank-0 candidate with a stronger prior result.
    b=json.loads((D/'../2026-12-07-give-the-left-cap-a-real-centre-guard/literal-left-guard-and-mirrors.json').read_text())['left_cap']
    B={tuple(t)for t in b['edges']};S=set(range(27,45))
    assert {f for f in B if max(f)<26}==C and (C|links)==old
    rim=(28,30,31,36,37);bank={p,27,29,32,33,34,35}
    old_core=(clique(bank)-{(27,29)})|{e(a,b)for a in bank for b in rim}|{(28,31),(28,37),(30,31),(30,36),(36,37)}
    for y in Y:
        F0={e(p if u==y else u,p if v==y else v)for u,v in B if {u,v}<=S|{p,y}}
        assert (p,p) not in F0
        assert {g for g in F0 if set(g)<=bank|set(rim)}==old_core and len(old_core)==60
    # Hence each right private arm gives a path by the old 12/60 result;
    # their common-root contractions restore the LABELLED closed 26/141,
    # although this restoration does not itself contain a literal K9.
    print('77/444 exact ten; 83/444 native proper nine with both real guards. Old 54/310 right-transfer closure rechecked.')


if __name__ == '__main__':
    main()
