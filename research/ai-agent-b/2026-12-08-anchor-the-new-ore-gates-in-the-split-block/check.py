"""Rebuild the two three-anchor layouts and verify which clears inherited density."""
import base64
import gzip
import itertools as it
import json
from pathlib import Path
import networkx as nx
from euler import best_score


def e(u,v):return tuple(sorted((u,v)))


def es(U):return {e(*f)for f in U}


def K(U):return es(it.combinations(U,2))


def G(V,E):
    g=nx.Graph()
    g.add_nodes_from(V)
    g.add_edges_from(E)
    return g


def parts(n,E,k):
    old=[{u for u,w in E if w==v}for v in range(n)]
    word=[]
    def visit(used):
        if len(word)==n:
            yield tuple(word)
            return
        blocked={word[u]for u in old[len(word)]}
        for c in range(min(used+1,k)):
            if c not in blocked:
                word.append(c)
                yield from visit(max(used,c+1))
                word.pop()
    yield from visit(0)


def base(a):
    E=es(a['edges'])
    F=es(a['F'])
    P=list(map(es,a['pages']))
    assert len(E)==120 and a['n']==23 and not P[0]&P[1] and P[0]|P[1]==E
    for U in P:
        ok,rot=nx.check_planarity(G(range(23),U))
        assert ok
        rot.check_structure()
    w=a['nine']
    assert len(w)==23 and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
    g,=a['gates']
    D=set(g['D'])
    Q=E&K(D)
    A={v for v in D if sum(v in f for f in Q)==len(D)-1}
    B=D-A
    ring=G(B,Q&K(B))
    assert len(A)==len(B)==5 and nx.is_connected(ring) and all(d==2 for _,d in ring.degree())
    assert Q==K(A)|es(ring.edges)|es(it.product(A,B))
    assert es(it.product([11],D))<=E
    assert all(any(e(u,v)in E for u in (4,12))for v in D)
    assert e(11,12)in F and F==E&K(set(range(13)))
    # The first rank-eight donor blocks equality of 12 and 4:
    # with 11 different from 12, its whole body would lose two colours.
    C=[12,9,10]
    assert K(C)|es(it.product([11],C))<=F
    cand=[1,2,3,6,8]
    H=G(set(range(23))-set(C),{f for f in P[1]if not set(f)&set(C)})
    assert all(not nx.has_path(H,11,v) for v in cand)
    words=list(parts(13,F,9))
    assert len(words)==75
    assert all(w[12]==w[4] or any(w[11]==w[r]for r in cand)for w in words)
    return E,C,cand


def verify(z,E0,C,cand,split):
    E=es(z['edges'])
    n=z['n']
    w=z['colouring10']
    assert (n,len(E))==(93,530) and len(w)==n and set(w)<=set(range(10)) and all(w[u]!=w[v]for u,v in E)
    D=K(range(9))-{(0,1)}
    D|=K(range(9,17))|es(it.product([0],range(9,13)))|es(it.product([1],range(13,17)))
    assert len(D)==71
    # In eight colours the missing K9 edge has equal ends, which
    # would restore K9 in the split piece of this Ore composition.
    ours=E0.copy()
    seen=set(range(23))
    B=[set(range(13)),{11,12,4}|set(range(13,23))]
    father=[-1,0]
    assert [g['target']for g in z['shared_sparse_Ore_gates']]==cand
    for g in z['shared_sparse_Ore_gates']:
        r=g['target']; M=g['ore_map']; H=set(g['reserves'])
        assert len(M)==len(set(M))==17 and set(M)&seen==set(C) and H<set(M)-set(C)
        assert [M[i]for i in ((10,11,12)if split else(2,3,4))]==C
        assert H=={M[5],M[9]}
        ours|=es((M[u],M[v])for u,v in D)|es(it.product([11],set(M)-H))|es(it.product([r],H))
        seen.update(M)
        ends=[set(M[:9])|{11,r},set(M[9:])|set(M[:2])|{11,r}]
        k=len(B)
        B+=ends[::(-1 if split else 1)]
        father.extend((0,k))
    assert ours==E and seen==set(range(n))
    # If a remaining right mark equals probe 11, that donor sees the
    # common hue on every vertex and cannot use nine distinct colours.
    x,S=best_score(E,B,father)
    assert x==(-15 if split else -8)
    assert len(S)==(3 if split else 43)
    print(f'93/530 exact ten; {"split" if split else "dense"} overlap: maximum induced edge score {x} at order {len(S)}')


def main():
    f=Path(__file__).with_name('receipt.json.gz.b64')
    r=json.loads(gzip.decompress(base64.b64decode(f.read_text())))
    E,C,V=base(r['base'])
    verify(r['probed_cap_overlap'],E,C,V,False)
    verify(r['split_overlap'],E,C,V,True)


if __name__=='__main__':
    main()
