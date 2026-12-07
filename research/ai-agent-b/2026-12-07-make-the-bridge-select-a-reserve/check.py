"""Replay the actual 41-label switch and both same-hue branches."""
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


def main():
    D=Path(__file__).parent
    q=json.loads((D/'literal-switch.json').read_text())
    s=json.loads((D/q['source']).read_text())
    N=q['n'];P=drawing(N,[q['edges_part1'],q['edges_part2']]);E=set.union(*P)
    assert N==41 and len(E)==205
    J=q['old_to_new'];A,B=s['parts']
    assert len(J)==42 and len(set(J))==41 and set(J)==set(range(N))
    x,y=q['old_hinge_roles'];h,k=A['ports'][2],21+B['ports'][2]
    assert x<19 and 21<=y<40 and J[x]==J[y]==q['hinge']
    f,g=[tuple(t)for t in q['deleted_edges']]
    assert f==edge(x,h) and g==edge(y,k) and edge(h,k) in {tuple(r)for r in s['pages'][q['bridge_page']]}
    assert {f,g}<={tuple(r)for r in s['pages'][q['bridge_page']]}
    D0={tuple(t)for t in A['donor_edges']};D1={edge(21+u,21+v)for u,v in B['donor_edges']}
    assert f in D0 and g in D1
    assert not eight_colour_exists(19,D0) and not eight_colour_exists(19,{(u-21,v-21)for u,v in D1})
    P0=[{edge(J[u],J[v])for u,v in {tuple(t)for t in V}-{f,g}}for V in s['pages']]
    assert P==P0
    R={edge(J[u],J[v])for u,v in (D0|D1|{edge(h,k)})-{f,g}}
    W=q['inputs'];H=q['outputs'];V=set(range(N))-set(W)
    assert W==[J[u]for u in A['ports'][:2]]+[J[u+21]for u in B['ports'][:2]]
    assert H==[J[h],J[k]] and edge(*H) in E
    assert R=={tuple(t)for t in q['donor_edges']}=={t for t in E if set(t)<=V}
    assert {v for t in E if set(t)&set(W) for v in t if v in V}==V-set(H)
    # In eight colours each old deletion forces its endpoints to agree.
    # The common hinge thus gives both ends of the retained bridge one
    # hue, impossible. So the reassembled donor needs at least nine.
    # A common input hue must therefore appear at an output in nine
    # colours, and the output edge forbids it from appearing at both.
    word(q['colouring9'],N,9,E)
    branches=set()
    for s in q['equal_inputs_words']:
        c=s['word'];v=s['output']
        word(c,N,9,E)
        assert v in H and all(c[u]==0 for u in W+[v])
        assert sum(c[u]==0 for u in H)==1
        branches.add(v)
    assert branches==set(H)
    print('41/205 native switch, true shared Hajós hinge, both one-hot nine-colour branches replayed.')


def three():
    D=Path(__file__).parent
    q=json.loads((D/'literal-three-input-switch.json').read_text())
    s=json.loads((D/'../2026-12-07-bridge-the-shared-gate-face/literal-39-204.json').read_text())
    G=drawing(39,[s['edges_part1'],s['edges_part2']])
    X=drawing(39,[q['edges_part1'],q['edges_part2']])
    E=set.union(*X);assert q['n']==39 and list(map(len,X))==[101,101]
    h,k=s['bridge'];t=q['hinge'];Y={edge(h,t),edge(k,t)}
    assert t==17 and t in s['shared'] and Y=={tuple(f)for f in q['deleted_edges']}
    assert Y<=set.union(*G) and X==[U-Y for U in G]
    W=q['inputs'];H=q['outputs'];assert W==s['inputs'] and H==[h,k] and edge(h,k) in E
    D0={tuple(f)for U in s['local_pages']for f in U if max(f)<19};J=s['second_map']
    assert len(D0)==85 and not eight_colour_exists(19,D0)
    D1={edge(J[u],J[v])for u,v in D0}
    assert edge(h,t) in D0 and edge(k,t) in D1
    # Each eight-coloured donor-minus-one-edge would equate its output
    # to the same actual gate. Their original output bridge forbids it.
    assert (D0|D1|{edge(h,k)})-Y<={f for f in E if not set(f)&set(W)}
    assert {v for f in E for v in f if set(f)&set(W) and v not in W}==(set(range(39))-set(W)-{h,k})
    R=set()
    for x in q['words']:
        c=x['word'];v=x['output'];word(c,39,9,E)
        assert v in H and all(c[u]==0 for u in W+[v]) and sum(c[u]==0 for u in H)==1
        R.add(v)
    assert R==set(H)
    print('39/202 native switch uses three inputs, two real gates and both one-hot branches.')


if __name__ == '__main__':
    main()
    three()
