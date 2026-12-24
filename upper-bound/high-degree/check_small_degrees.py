"""Computer check for Proposition 2 in FOUR_HIGH_VERTICES.md.

h mutually adjacent high vertices ("hubs") each have degree d. N other vertices are each
adjacent to at least one hub. A set S is good if it is 3-colourable and every hub outside S
has at least d - 9 neighbours in S. The check shows: if there is no K9, a good S exists.

A SAT solver proposes the hub neighbourhoods and the graph between the N vertices. Each
proposal is answered by a K9 or by a good S, and that answer is added as a clause ("lemma").
When no proposal is left, every lemma is verified again from its definition, and the lemmas
are given to a second solver with a different encoding of the degree condition.

Usage: python3 check_small_degrees.py [h d]      default 4 15; needs python-sat
"""
import itertools
import random
import sys
import time
from multiprocessing import Pool

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical153, Glucose4


def variables(h, N):
    pool = IDPool()
    hub = {(u, x): pool.id(('hub', u, x)) for u in range(N) for x in range(h)}
    edge = {}
    for u, v in itertools.combinations(range(N), 2):
        edge[u, v] = edge[v, u] = pool.id(('edge', u, v))
    return pool, hub, edge


def base_clauses(h, d, N, pool, hub, encoding):
    """Every hub has d-h+1 outside neighbours, everyone sees a hub, hub vectors are sorted."""
    out = [[hub[u, x] for x in range(h)] for u in range(N)]
    for x in range(h):
        out += CardEnc.equals([hub[u, x] for u in range(N)], d - h + 1, vpool=pool, encoding=encoding).clauses
    for u in range(N - 1):
        same = []
        for x in range(h):
            a, b = hub[u, x], hub[u + 1, x]
            out.append(same + [a, -b])
            eq = pool.id(('eq', u, x))
            out += [same + [eq, a, b], same + [eq, -a, -b]]
            same = [-eq]
    return out


def clique(vertices, adj, size):
    def extend(cand, cur):
        if len(cur) == size:
            return cur
        for i, u in enumerate(cand):
            if len(cur) + len(cand) - i < size:
                return None
            found = extend([v for v in cand[i + 1:] if adj[u][v]], cur + [u])
            if found:
                return found
        return None
    return extend(sorted(vertices, key=lambda u: -sum(adj[u])), [])


def good_set(h, d, N, sees, adj, rnd):
    """Three independent classes with hubs 0..j-1 of some j-subset in classes 0..j-1."""
    for j in (3, 2, 1, 0):
        for inside in itertools.combinations(range(h), j):
            outside = [x for x in range(h) if x not in inside]
            need = d - 9 - j
            pool = IDPool()
            c = {(u, k): pool.id((u, k)) for u in range(N) for k in range(3)}
            used = {u: pool.id(u) for u in range(N)}
            with Glucose4() as s:
                for u in range(N):
                    s.add_clause([-used[u]] + [c[u, k] for k in range(3)])
                    for k in range(3):
                        s.add_clause([-c[u, k], used[u]])
                    for k, x in enumerate(inside):
                        if x in sees[u]:
                            s.add_clause([-c[u, k]])
                    for v in range(u):
                        if adj[u][v]:
                            for k in range(3):
                                s.add_clause([-c[u, k], -c[v, k]])
                ok = True
                for x in outside:
                    near = [used[u] for u in range(N) if x in sees[u]]
                    if len(near) < need:
                        ok = False
                    elif need > 0:
                        for cl in CardEnc.atleast(near, need, vpool=pool, encoding=EncType.seqcounter).clauses:
                            s.add_clause(cl)
                if not ok or not s.solve():
                    continue
                true = set(s.get_model())
            colour = {u: next(k for k in range(3) if c[u, k] in true)
                      for u in range(N) if used[u] in true}
            order = list(colour)
            rnd.shuffle(order)
            for u in order:                       # drop vertices that are not needed
                if all(sum(x in sees[v] for v in colour if v != u) >= need for x in outside):
                    del colour[u]
            witness = {x: tuple([v for v in colour if x in sees[v]][:max(0, need)]) for x in outside}
            return 'S', inside, tuple(sorted(colour.items())), tuple(sorted(witness.items()))
    return None


def lemma_clause(h, d, lemma, hub, edge):
    """Check a lemma from its definition and return the clause it proves."""
    if lemma[0] == 'K9':
        _, hubs, us = lemma
        assert len(set(hubs)) + len(set(us)) == 9
        return ([-hub[u, x] for u in us for x in hubs] +
                [-edge[p] for p in itertools.combinations(us, 2)])
    _, inside, colour, witness = lemma
    assert len(set(inside)) == len(inside) <= 3
    colour, clause = dict(colour), []
    assert set(colour.values()) <= {0, 1, 2}
    for u, v in itertools.combinations(colour, 2):
        if colour[u] == colour[v]:
            clause.append(edge[u, v])             # the class must be independent
    for k, x in enumerate(inside):
        clause += [hub[u, x] for u in colour if colour[u] == k]
    witness = dict(witness)
    assert set(witness) == set(range(h)) - set(inside)
    for x, us in witness.items():
        assert set(us) <= set(colour) and len(set(us)) + len(inside) >= d - 9
        clause += [-hub[u, x] for u in us]
    return clause


def run(job):
    h, d, N = job
    start, rnd = time.time(), random.Random(N)
    pool, hub, edge = variables(h, N)
    lemmas = []
    with Cadical153(bootstrap_with=base_clauses(h, d, N, pool, hub, EncType.seqcounter)) as master:
        while master.solve():
            true = set(master.get_model())
            sees = [{x for x in range(h) if hub[u, x] in true} for u in range(N)]
            adj = [[u != v and edge[u, v] in true for v in range(N)] for u in range(N)]
            new = []
            for j in range(h + 1):
                for hubs in itertools.combinations(range(h), j):
                    found = clique([u for u in range(N) if sees[u] >= set(hubs)], adj, 9 - j)
                    if found:
                        new.append(('K9', hubs, tuple(found)))
            if not new:
                lemma = good_set(h, d, N, sees, adj, rnd)
                if lemma is None:
                    return N, 'BAD NEIGHBOURHOOD', [sorted(s) for s in sees], adj
                new = [lemma]
            for lemma in new:
                master.add_clause(lemma_clause(h, d, lemma, hub, edge))
            lemmas += new
    pool, hub, edge = variables(h, N)
    clauses = base_clauses(h, d, N, pool, hub, EncType.totalizer)
    clauses += [lemma_clause(h, d, lemma, hub, edge) for lemma in lemmas]
    with Glucose4(bootstrap_with=clauses) as second:
        assert second.solve() is False
    return N, 'ok', len(lemmas), round(time.time() - start, 1)


if __name__ == '__main__':
    h, d = map(int, sys.argv[1:3]) if len(sys.argv) > 2 else (4, 15)
    start = time.time()
    jobs = [(h, d, N) for N in range(d - h + 1, h * (d - h + 1) + 1)]
    failed = 0
    with Pool() as p:
        for r in p.imap(run, jobs):
            failed += r[1] != 'ok'
            print(*r[:4], flush=True)
    print(f'{h} mutually adjacent vertices of degree {d}: {len(jobs)} values of N, {failed} failures, '
          f'{time.time() - start:.0f} s')
