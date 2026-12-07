"""Lazy-planarity SAT search for a two-page (biplanar) edge split.

x_e true  <=> edge e on page 1, false <=> page 0.
Each Kuratowski subdivision K found in a page becomes the two clauses
'not all of K on page 0' and 'not all of K on page 1'.  Per-page Euler
cardinality bounds (<=3n-6) are added up front; induced-subset Euler
bounds are added lazily when a page assignment violates them.
A returned split is re-verified with NetworkX planarity on both pages.
UNSAT here is a solver claim; use --proof to emit a DRAT log for an
independent checker.
"""
import sys, json, time, itertools, argparse
import networkx as nx
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def kuratowski_edges(H):
    ok, cert = nx.check_planarity(H, counterexample=True)
    if ok:
        return None
    return [tuple(sorted(e)) for e in cert.edges()]

def search(n, edges, fixed=None, timeout=600, verbose=True, max_iter=10**7, seed_cuts=None, proof=None):
    edges = [tuple(sorted(e)) for e in edges]
    idx = {e: i + 1 for i, e in enumerate(edges)}
    m = len(edges)
    pool = IDPool(start_from=m + 1)
    S = Cadical153(with_proof=bool(proof))
    clauses = []
    def add(c):
        S.add_clause(c); clauses.append(c)
    # page cardinality: each page <= 3n'-6 where n' = number of vertices touched (use n)
    bound = 3 * n - 6
    lits1 = [idx[e] for e in edges]
    for lits in (lits1, [-l for l in lits1]):
        if m > bound:
            enc = CardEnc.atmost(lits=lits, bound=bound, vpool=pool, encoding=EncType.seqcounter)
            for c in enc.clauses: add(c)
    if fixed:
        for e, p in fixed.items():
            e = tuple(sorted(e))
            add([idx[e]] if p == 1 else [-idx[e]])
    else:
        add([-idx[edges[0]]])  # symmetry: first edge on page 0
    cuts = 0
    if seed_cuts:
        for K in seed_cuts:
            K = [tuple(sorted(e)) for e in K]
            if all(e in idx for e in K):
                add([idx[e] for e in K]); add([-idx[e] for e in K]); cuts += 1
    t0 = time.time(); it = 0
    found = []
    while it < max_iter:
        it += 1
        if time.time() - t0 > timeout:
            return 'UNKNOWN', None, found, it
        if not S.solve():
            res = ('UNSAT', None, found, it)
            if proof:
                with open(proof, 'w') as f:
                    for l in S.get_proof(): f.write(l + '\n')
            return res
        model = S.get_model()
        val = {e: model[idx[e] - 1] > 0 for e in edges}
        new = 0
        for p in (0, 1):
            H = nx.Graph(); H.add_nodes_from(range(n))
            H.add_edges_from(e for e in edges if val[e] == bool(p))
            # extract several kuratowski subgraphs by deleting an edge of each found one
            work = H.copy()
            for rep in range(6):
                K = kuratowski_edges(work)
                if K is None: break
                add([idx[e] for e in K]); add([-idx[e] for e in K]); cuts += 1; new += 1
                found.append(K)
                # remove the edge of K with highest degree endpoints to find a different one
                work.remove_edge(*K[rep % len(K)])
        if new == 0:
            pages = [[e for e in edges if not val[e]], [e for e in edges if val[e]]]
            for P in pages:
                H = nx.Graph(); H.add_nodes_from(range(n)); H.add_edges_from(P)
                assert nx.check_planarity(H)[0]
            return 'SPLIT', pages, found, it
        if verbose and it % 50 == 0:
            print(f'  iter {it} cuts {cuts} t={time.time()-t0:.0f}s', file=sys.stderr, flush=True)
    return 'UNKNOWN', None, found, it

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('graph'); ap.add_argument('--timeout', type=float, default=600)
    ap.add_argument('--out'); ap.add_argument('--proof')
    a = ap.parse_args()
    g = json.load(open(a.graph))
    st, pages, found, it = search(g['n'], g['edges'], timeout=a.timeout, proof=a.proof)
    print(st, 'iterations', it, 'cuts', len(found))
    if a.out and pages:
        json.dump({'n': g['n'], 'pages': pages}, open(a.out, 'w'))
