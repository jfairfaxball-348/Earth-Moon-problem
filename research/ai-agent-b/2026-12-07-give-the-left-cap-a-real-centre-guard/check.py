"""Replay two mandatory-route proofs and the distinct real guard."""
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


def C(S):
    return {e(u,v)for u,v in itertools.combinations(S,2)}


def biplanar_obstruction(target):
    n=target['n']; E={tuple(f)for f in target['edges']}; word(target['ten'],n,10,E)
    assert (n,len(E)) in {(63,360),(54,310)}
    D=set(range(27,45))
    bank={14,27,29,32,33,34,35}
    rim=(28,30,31,36,37)
    rims=[(28,31),(28,37),(30,31),(30,36),(36,37)]
    for a in (2,7):
        U=D|{14,a}
        H={e(14 if u==a else u,14 if v==a else v)for u,v in E if {u,v}<=U}
        assert (14,14) not in H and 26 not in U
        W=(C(bank)-{(27,29)})|{e(x,y)for x in bank for y in rim}|{e(*f)for f in rims}
        assert {f for f in H if set(f)<=bank|set(rim)}==W and len(W)==60
    K={0,2,3,4,5,6,7,8,14}
    assert C(K)-E=={(2,14),(7,14)}
    # Each nonedge has a route in some sheet, or identifying its
    # disconnected endpoints in the two sheets of its private wing
    # would realize the certified 12/60. In a single sheet the
    # two route interiors can be contracted together toward 14.


def exact_open(target):
    e0={tuple(f)for f in target['edges']};n=target['n'];word(target['ten'],n,10,e0)
    assert n==54 and len(e0)==310 and target['guard']==4
    left=set(range(14));right=set(range(15,26));S={2,7,13};T={17,20,21}
    def not8(V,F):
        D={u:i for i,u in enumerate(sorted(V))}
        assert not eight_colour_exists(len(V),{e(D[a],D[b])for a,b in F if {a,b}<=V})
    not8(left,e0)
    assert {x for x in left if e(x,14) not in e0}==S and e(14,19) in e0
    H=e0|{e(x,19)for x in T}
    not8(right,H)
    assert all(e(u,14) in e0 or all(e(u,x) in e0 for x in S)for u in right)
    # When 19 matches none of T, all three trial edges preserve nine;
    # the resulting nine-chromatic right block excludes the hue of 14.
    D=set(range(26,45))
    not8(D,e0)
    assert all({u for u in D if e(u,19) in e0 or e(u,x) in e0}==D-{26}for x in T)
    V=set(range(45,54))|{4,26}
    not8(V,e0)
    assert {u for u in V if e(u,14) not in e0}=={26,49}
    assert all(e(x,49) in e0 for x in S)
    # So 26 takes the distinct hues of 14 and 19, impossible in nine.
    return e0


def main():
    p=json.loads(Path(__file__).with_name('literal-left-guard-and-mirrors.json').read_text())
    for q in p['closed']:
        biplanar_obstruction(q)
    a=p['actual'];b=p['left_cap'];E=exact_open(b)
    P=drawing(54,[a['edges_part1'],a['edges_part2']]);F=set.union(*P)
    assert len(F)>=292 and E-F=={tuple(f)for f in a['missing']} and F<=E
    word(a['colouring9'],54,9,F)
    print('Closed both named mandatory-route targets; left-cap target exact ten and native restriction',len(F),'/310.')


if __name__ == '__main__':
    main()
