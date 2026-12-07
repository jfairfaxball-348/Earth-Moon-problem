"""Verify literal paths, sheets, and the exact 10-colour quotient, not the search."""
import base64
import gzip
import json
from itertools import combinations, product
from pathlib import Path

import networkx as nx


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def edges(pairs):
    return {edge(*f) for f in pairs}


def graph(n, E):
    assert all(0 <= u < v < n for u, v in E)
    g = nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(E)
    return g


def proper(n, E, col, count):
    assert len(col) == n and set(col) <= set(range(count))
    assert all(col[u] != col[v] for u, v in E)


def sheets(n, pages, count, col):
    A, B = map(edges, pages)
    assert not A & B
    assert list(map(len, (A, B))) == list(map(len, pages))
    for W in (A, B):
        ok, embedding = nx.check_planarity(graph(n, W))
        assert ok
        embedding.check_structure()
    proper(n, A | B, col, count)
    return A, B


def clique(U):
    return edges(combinations(U, 2))


def cycle(U):
    return edges(zip(U, U[1:] + U[:1]))


def donor():
    # K5 join C5 requires eight colours: five disjoint from the odd ring's three.
    return clique(range(5)) | cycle(list(range(5, 10))) | edges(product(range(5), range(5, 10)))


def strip(R, H):
    return edges(zip(R, R[1:])) | edges(product(H, R)) | clique(H)


def verify_mount(a, n, m, k, more):
    assert a['n'] == n and a['outside_two'] == more
    P = sheets(n, [a['edges_part1'], a['edges_part2']], 9, a['colouring9'])
    E = P[0] | P[1]
    assert E == edges(a['edges']) and len(E) == m
    R, H, p = (a[key] for key in ('actual_right_path', 'private_reserve_positions', 'actual_probe_pair'))
    assert len(set(R)) == k and set(R) <= set(a['right'])
    assert set(p) <= set(a['probes']) and len(p) == 2
    F = edges(a['frame_edges'])
    V = set(a['right'] + a['probes'])
    assert F == {f for f in E if set(f) <= V}
    if 'outer_probe_cycle' in a:
        pc=a['outer_probe_cycle']
        assert len(set(pc))==5 and a['outer_probe_centre'] not in pc
        assert {a['outer_probe_centre'],*pc} == set(a['probes'])
        assert cycle(pc) | edges(product([a['outer_probe_centre']],pc)) == F & clique(a['probes'])
        G=edges(a['virtual_probe_seams'])
        assert len(G)==3 and G <= cycle(pc)
        for W in P:
            ok,embedding=nx.check_planarity(graph(n,W|G))
            assert ok
            embedding.check_structure()
    else:
        assert clique(a['probes']) <= F
    M = dict(a['donor_map'])
    assert len(M) == len(set(M.values())) == 12 + k
    assert [M[i] for i in range(10, 12 + k)] == p + R
    assert [M[i] for i in range(2)] == H
    assert {M[i] for i in range(10)} == set(range(n)) - V
    assert E == F | edges((M[u], M[v]) for u,v in donor()) | edges(product(p, [M[i] for i in range(2, 10)])) | edges(product(R, H))
    if more:
        outside=[v for v in a['probes'] if all(edge(v,w) in F for w in a['right'])]
        assert len(outside)>=2 and any(e in F for e in clique(outside))
    assert strip(R, H) <= P[a['path_page']]
    assert clique(R) & E - edges(zip(R, R[1:])) <= P[1 - a['path_page']]


def all_partitions(V, E, k):
    # Restricted-growth set partitions in a fixed (non-DSATUR) vertex order.
    previous = [{u for u,w in E if w == v} for v in range(V)]
    word = []
    def visit(used):
        if len(word) == V:
            yield tuple(word)
            return
        forbidden = {word[u] for u in previous[len(word)]}
        for c in range(min(used + 1, k)):
            if c not in forbidden:
                word.append(c)
                yield from visit(max(used, c + 1))
                word.pop()
    yield from visit(0)


def has_structural_rank_eight(D, size):
    G=graph(size,D)
    if size==10:
        return nx.is_isomorphic(G,graph(10,donor()))
    if size!=15:
        return False
    # Recognize the Ore sum: a K8 with one edge deleted, joined to
    # a split-vertex K8 through that nonedge. In a seven-word the
    # K8-e ends MUST agree; collapsing them restores the other K8.
    for x,y in combinations(range(size),2):
        xy=edge(x,y)
        if xy in D:
            continue
        C=sorted((set(U) for U in nx.connected_components(nx.restricted_view(G,[x,y],[]))),key=len)
        if list(map(len,C))!=[6,7]:
            continue
        B,R=C
        H=clique(sorted(B|{x,y}))-{xy}
        if not H <= D or not clique(sorted(R)) <= D:
            continue
        split_edges=D-(H|clique(sorted(R)))
        if len(split_edges)!=7:
            continue
        if all(sum(edge(u,v) in split_edges for u in (x,y))==1 for v in R):
            return True
    # Alternatively recognize the exact Hajós sum of two K8 graphs by finding the crossbridge
    # and then the articulation left after removing it.
    for u,v in sorted(D):
        G.remove_edge(u,v)
        for x in nx.articulation_points(G):
            X=[set(Q) for Q in nx.connected_components(nx.restricted_view(G,[x],[]))]
            if len(X)!=2 or sorted(map(len,X))!=[7,7]:
                continue
            B,C=X
            if u in C:B,C=C,B
            if u not in B or v not in C:
                continue
            W={f for f in D-{(u,v)} if set(f)<=B|{x}}
            Z={f for f in D-{(u,v)} if set(f)<=C|{x}}
            if W==clique(sorted(B|{x}))-{edge(x,u)} and Z==clique(sorted(C|{x}))-{edge(x,v)} and D==W|Z|{(u,v)}:
                return True
        G.add_edge(u,v)
    return False


def verify_target(z):
    target = z['target']
    n, E = target['n'], edges(target['edges'])
    N = z['n']
    assert n <= N and len(E)==len(target['edges'])
    P = sheets(N, [z['edges_part1'], z['edges_part2']], 9, z['colouring9'])
    J = z['quotient_map']
    assert len(J) == N and set(J) == set(range(n))
    assert J[:len(target['right']+target['probes'])] == list(range(len(target['right']+target['probes'])))
    assert all(J.count(p) == 1 for p in target['probes'])
    projected = edges((J[u], J[v]) for u,v in P[0] | P[1])
    assert len(projected) == len(P[0] | P[1]) == len(E) and projected == E
    proper(n, E, target['colouring10'], 10)
    F = edges(target['actual_shell'])
    frame = set(target['right'] + target['probes'])
    assert frame == set(range(len(frame)))
    assert F == {f for f in E if set(f) <= frame}
    pc=target['probe_cycle'];centre=target['probe_centre']
    assert len(pc)==5 and set(pc+[centre])==set(target['probes'])
    assert cycle(pc)|edges(product([centre],pc))==F&clique(target['probes'])
    EM, private, gates = set(F), set(), []
    for i, row in enumerate(target['pair_conflicts']):
        p, R, M = row['probes'], row['right'], row['maps']
        H = set(row['holes'])
        d=len(M)-len(R)-2
        assert H and H < set(range(d))
        assert len(M) == len(set(M)) == d+2+len(R) and M[d:] == p + R
        assert set(p) <= set(target['probes']) and edge(*p) in F
        assert set(R) <= set(target['right'])
        assert not set(M[:d]) & (private | frame)
        private.update(M[:d])
        allowed = edges(row['sources_edges'])
        D = {f for f in allowed if f[1] < d}
        assert has_structural_rank_eight(D,d)
        W = D | edges(product((d,d+1),set(range(d))-H)) | edges(product(range(d+2,len(M)),H))
        if i:
            assert W == edges(row['sources_edges'])
        if not i:
            assert len(H) == 2
            assert edges(row['sources_edges']) == donor()
            assert R == target['actual_right_path']
            assert any(strip(R, [M[x] for x in sorted(H)]) <= A for A in P)
        EM |= edges((M[u],M[v]) for u,v in W)
        gates.append((p,R))
    assert EM == E and private | frame == set(range(n))
    counts = [0,0]
    for word in all_partitions(len(frame), F, 9):
        # If the two adjacent p hues both appear on R, every body vertex
        # loses both hues; the eight-chromatic body cannot use only seven.
        hits = [{word[u] for u in p} <= {word[v] for v in R} for p,R in gates]
        assert any(hits)
        counts[0] += 1
        counts[1] += hits[0]
    assert counts == [target['nine_frame_partition_count'], target['frame_partitions_covered_by_real_path']]
    print(f'{n}/{len(E)} exact 10; all {counts[0]} frame partitions blocked, {counts[1]} by the original path')
    print(f'{N}/{len(E)} distinct proper-nine drawing, page sizes {[len(w) for w in P]}')


def verify_sparse_gate(a):
    n=a['n'];G=edges(a['donor_body']);S=set(a['common_contacts']);H=set(a['right_contacts'])
    p=a['probe_labels'];R=a.get('right_pair',a.get('right_batch'))
    assert len(p)==2 and len(R)>=2 and len(set(p+R))==2+len(R)
    d=n-len(p)-len(R)
    assert S|H==set(range(d)) and not S&H
    assert set(p+R)==set(range(d,n))
    assert d==15 and len(G)==55 and has_structural_rank_eight(G,d)
    P=sheets(n,[a['edges_part1'],a['edges_part2']],9,a['colouring9'])
    W=G | edges(product(p,S)) | edges(product(R,H)) | {edge(*p)}
    assert edges(a['edges']) == P[0]|P[1] == W
    for U in P:
        ok,embedding=nx.check_planarity(graph(n,U|{edge(*p)}))
        assert ok
        embedding.check_structure()
    # The probe seam belongs to the frame already. Other edges and
    # private vertices are new, so this is the local Euler-room contribution.
    room=6*d-(len(W)-1)
    print(f'{n}/{len(W)} sparse paired gate: sheets {[len(U) for U in P]}, marginal Euler room {room}')


def main():
    f = Path(__file__).with_name('receipt.json.gz.b64')
    bank = json.loads(gzip.decompress(base64.b64decode(f.read_text())))
    for name,a in sorted(bank.get('sparse', {}).items()):
        print(name)
        verify_sparse_gate(a)
    for name,a in sorted(bank.get('mounts', {}).items()):
        verify_mount(a, a['n'], len(a['edges']), len(a['actual_right_path']), a['outside_two'])
        print(f'{name}: {a["n"]}/{len(a["edges"])} original-label path mount')
    for name,z in sorted(bank.get('targets', {}).items()):
        print(name)
        verify_target(z)


if __name__ == '__main__':
    main()
