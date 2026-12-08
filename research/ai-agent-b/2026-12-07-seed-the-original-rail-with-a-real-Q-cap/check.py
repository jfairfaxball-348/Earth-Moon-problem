"""Rebuild the Ore chain, check its two pages and certify the exact rail target."""
import base64
import gzip
from itertools import combinations, product
import json
from pathlib import Path

import networkx as nx
from euler import rail_score


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def es(U):
    return {edge(*f) for f in U}


def K(U):
    return es(combinations(U, 2))


def G(n, E):
    assert all(0 <= u < v < n for u, v in E)
    a = nx.Graph()
    a.add_nodes_from(range(n))
    a.add_edges_from(E)
    return a


def pentagon_join(V, k):
    A, B = V[:k], V[k:]
    assert len(B) == 5
    return K(A) | es(product(A, B)) | es(zip(B, B[1:] + B[:1]))


def proper(n, E, w, count):
    assert len(w) == n and set(w) <= set(range(count))
    assert all(w[u] != w[v] for u, v in E)


def verify_body(D):
    n = 10
    E = pentagon_join(list(range(n)), 5)
    assert E == es(D['start_edges'])
    # Start has rank eight. Every Ore composition preserves the lower
    # bound: a seven-word equates the deleted pair, rejoining the split
    # K8 or split K5+C5 into an eight-chromatic graph.
    for i, row in enumerate(D['steps']):
        final = i == len(D['steps']) - 1
        x, y = row['deleted']
        assert edge(x, y) in E
        V = row['vertices']
        assert V == list(range(n, n + (9 if final else 7)))
        L, R = map(set, (row['attach_left'], row['attach_right']))
        assert not L & R and L | R == set(V)
        if final:
            assert row['split_kind'] == 'split_K5_join_C5'
            assert len(L & set(V[:4])) == len(R & set(V[:4])) == 2
            B = pentagon_join(V, 4)
        else:
            assert row['split_kind'] == 'split_K8' and sorted((len(L), len(R))) == [3, 4]
            B = K(V)
        X = B | es(product([x], L)) | es(product([y], R))
        assert X == es(row['edges_added'])
        E = (E - {edge(x, y)}) | X
        n += len(V)
    t = len(D['steps']) - 1
    assert n == D['n'] == 19 + 7*t and len(E) == 79 + 27*t and E == es(D['edges'])
    Q=list(nx.find_cliques(G(n,E)))
    omega=max(map(len,Q))
    if D.get('first_edge',[0,1])==[0,5]:
        assert omega==7 and all({0,1} <= set(X) <= set(range(10)) for X in Q if len(X)==7)
    else:
        assert omega==6
    proper(n, E, D['colouring8'], 8)
    P, Q = map(es, D['pages'])
    assert not P & Q and E == P | Q
    for U in (P, Q):
        ok, rotation = nx.check_planarity(G(n, U))
        assert ok
        rotation.check_structure()
    print(f'Exact eight, clique {omega}, {n}/{len(E)}, actual sheets {len(P)}+{len(Q)}')
    return n, E, t


def verify_rail(D, body_n, body_E, t):
    n = D['n']
    assert len(D['bodies']) == 3 and D['probes'] == [0, 1]
    occupied = {0, 1}
    E, a, b = {(0, 1)}, [], []
    for row in D['bodies']:
        V = row['vertices']
        assert len(V) == body_n and len(set(V)) == body_n and not set(V) & occupied
        x, y = row['holes']
        assert x != y and {x, y} <= set(V)
        a.append(x)
        b.append(y)
        occupied.update(V)
        E |= es((V[u], V[v]) for u, v in body_E)
        E |= es((p, u) for p, h in zip((0, 1), (x, y)) for u in V if u != h)
    assert occupied == set(range(n))
    assert D['rails'] == [a, b]
    E |= K(a) | K(b)
    assert E == es(D['edges']) and n == 59 + 21*t and len(E) == 352 + 123*t
    proper(n, E, D['colouring10'], 10)
    # With nine colours each body must either match probe 0 at its
    # unique hole or probe 1 at its unique hole. Otherwise it would
    # have at most seven colours. Each triangle pays for at most one
    # of its three holes, covering at most two bodies in total.
    for p, rail in enumerate((a, b)):
        for v in rail:
            assert edge(p, v) not in E
        assert K(rail) <= E
    assert D['deficit'] == 6*n-12-len(E) == 3*t-10
    return n, len(E)



def main():
    f=Path(__file__).with_name('receipt.json.gz.b64')
    data=json.loads(gzip.decompress(base64.b64decode(f.read_text())))
    for k,z in data.items():
        print(k)
        D=z['donor'];Q=z['rail_exact_target']
        n,m=verify_rail(Q,*verify_body(D))
        h=rail_score(D,Q)
        assert h['best_score']==-14 and not h['violation']
        print(f'exact {n}/{m}; max E(S)-6|S| over |S|>=3 is -14')
    z=data['ring_variant'];D=z['donor'];n=D['n']
    p,q=n,n+1
    J=set(range(10))|{p,q}
    cap=es(D['blocks'][0]['edges'])|es(product(range(10),(p,q)))|{edge(p,q)}
    assert len(cap)==60
    A=list(map(es,z['initial_Q_59']));B=list(map(es,z['actual_58_cap']))
    for P,F in ((A,cap-{edge(p,0)}),(B,cap-{edge(p,0),edge(q,1)})):
        assert not P[0]&P[1] and P[0]|P[1]==F
        for W in P:
            H=nx.Graph()
            H.add_nodes_from(J)
            H.add_edges_from(W)
            ok,R=nx.check_planarity(H)
            assert ok
            R.check_structure()
    E=es(D['edges'])|{edge(p,q)}|es(product(range(n),(p,q)))
    H={edge(p,0),edge(q,1)}
    for f in H:
        assert max(map(len,nx.find_cliques(G(n+2,E-{f}))))<=8
    print(f'legitimate two-probe 12/58 cap with sheets {[len(a)for a in B]}; restoring either missing contact alone produces no K9')


if __name__=='__main__':
    main()
