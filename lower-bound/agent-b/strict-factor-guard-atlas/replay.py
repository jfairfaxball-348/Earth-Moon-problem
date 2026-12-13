"""Regenerate a finite necessary-contact master and check each fresh DRAT refutation."""
import argparse
import hashlib
import itertools as it
import json
from pathlib import Path
import subprocess
import tempfile

SPECS = (((7, 7, 2), 2, 12), ((7, 6, 3), 2, 19),
         ((6, 6, 4), 1, 3), ((7, 5, 4), 0, 1))
GUARD = tuple(range(8))
BODY = tuple(range(10, 26))
MISSING = {(0, 1), (2, 3)}

def pairs(seq):
    return set(it.combinations(sorted(seq), 2))

def nxgraph(labels, edges):
    import networkx as nx
    graph = nx.Graph()
    graph.add_nodes_from(labels)
    graph.add_edges_from(edges)
    return graph

def atlas():
    import networkx as nx
    for sizes, maxextra, expected in SPECS:
        a, b, c = sizes
        blocks = (BODY[:a], BODY[a:a + b], BODY[a + b:a + b + c])
        base = set().union(*(pairs(x) for x in blocks))
        choices = sorted((u, v) for X, Y in it.combinations(blocks, 2) for u in X[:2] for v in Y[:2])
        found = []
        for n in range(maxextra + 1):
            for delta in it.combinations(choices, n):
                edges = base | set(delta)
                G = nxgraph(BODY, edges)
                if any(nx.is_isomorphic(G, H) for _, _, H in found):
                    continue
                found.append((delta, edges, G))
        assert len(found) == expected, (sizes, len(found))
        for delta, edges, _ in found:
            assert all(pairs(z) & edges for z in it.combinations(BODY, 4))
            yield sizes, delta, edges

def clause_system(edges):
    import networkx as nx
    from pysat.card import CardEnc
    literal = {f: i + 1 for i, f in enumerate(it.product(GUARD, BODY))}
    clauses = []
    top = len(literal)
    fixed = (pairs(range(10)) - MISSING) | edges | {(8, u) for u in BODY}
    induced_guard = nxgraph(GUARD, pairs(GUARD) - MISSING)
    outside_graph = nxgraph(BODY, edges)
    left = list(nx.find_cliques(induced_guard))
    right = list(nx.find_cliques(outside_graph))
    for (a, b), u in it.product(sorted(MISSING), BODY):
        clauses.append([literal[a, u], literal[b, u]])
    triples = [Z for Z in it.combinations(BODY, 3) if not pairs(Z) & edges]
    for a, Z in it.product(GUARD, triples):
        clauses.append([literal[a, u] for u in Z])
    # A K8 in A+B would create a literal K9 with the real universal vertex p.
    for k in range(1, 8):
        Q = sorted({q for C in left for q in it.combinations(sorted(C), k)})
        R = sorted({q for C in right for q in it.combinations(sorted(C), 8 - k)})
        for X, Y in it.product(Q, R):
            clauses.append([-literal[z] for z in it.product(X, Y)])
    def add_atmost(selected, upper):
        nonlocal top
        if upper < 0:
            clauses.append([])
        elif upper < len(selected):
            aux = CardEnc.atmost(lits=selected, bound=upper, top_id=top, encoding=1)
            top = max(top, aux.nv)
            clauses.extend(aux.clauses)
    add_atmost(list(literal.values()), 144 - len(fixed))
    # Optional easier hereditary Euler tests on a whole guard core and one/two exterior cliques.
    subsets = {tuple(sorted(C)) for C in right}
    subsets |= {tuple(sorted(set(X) | set(Y))) for X, Y in it.combinations(right, 2)}
    for W in sorted(subsets):
        Z = set(range(10)) | set(W)
        free = [j for e, j in literal.items() if set(e) <= Z]
        already = sum(set(e) <= Z for e in fixed)
        add_atmost(free, 6 * len(Z) - 12 - already)
    return top, clauses

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--drat-trim', type=Path, required=True)
    parser.add_argument('--row', type=int)
    args = parser.parse_args()
    from pysat.solvers import Glucose4
    result = []
    with tempfile.TemporaryDirectory() as scratch:
        folder = Path(scratch)
        for i, (sizes, delta, E) in enumerate(atlas()):
            if args.row is not None and args.row != i:
                continue
            top, F = clause_system(E)
            cnf = folder / 'scope.cnf'
            cnf.write_text('p cnf %d %d\n' % (top, len(F)) +
                           ''.join(' '.join(map(str, c)) + ' 0\n' for c in F))
            with Glucose4(bootstrap_with=F, with_proof=True) as solver:
                assert not solver.solve(), ('admissible contact assignment', i, sizes, delta)
                part = solver.get_proof()
            certificate = folder / 'scope.drat'
            certificate.write_text('\n'.join(part) + '\n')
            result0 = subprocess.run([str(args.drat_trim.resolve()), str(cnf), str(certificate)],
                                    capture_output=True, text=True, timeout=60)
            assert 's VERIFIED' in result0.stdout, (i, result0.stdout, result0.stderr)
            result.append(dict(case=i, cliques=sizes, extras=delta,
                               dimacs_sha256=hashlib.sha256(cnf.read_bytes()).hexdigest()))
            print('verified', i, sizes, delta, len(F), 'necessary clauses', flush=True)
    print(json.dumps(result, separators=(',', ':')))

if __name__ == '__main__':
    main()
