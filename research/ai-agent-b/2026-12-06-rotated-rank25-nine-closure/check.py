"""Independent ordinary-CNF replay of nine-colouring scopes near literal pages."""
import argparse, collections, gzip, itertools as it, json, subprocess, threading
from pathlib import Path

import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from pysat.solvers import Solver


def read(path):
    return json.loads(path.read_text())


def planes(n, edges):
    graph = nx.Graph()
    graph.add_nodes_from(range(n))
    graph.add_edges_from(edges)
    return nx.check_planarity(graph)[0]


def make_record(path):
    q, s = read(path / 'root.json'), read(path / 'status.json')
    assert s['state'] == 'native-unsat'
    assert len(s['proper_nine_palettes'])>0
    return {'proper_nine_palettes':s['proper_nine_palettes'],
            'root': {k: q[k] for k in ('n', 'edges_part1', 'edges_part2', 'colouring9')},
            **{k: s[k] for k in ('remove', 'insert', 'anchor', 'ranked_delete_pool',
                                 'deletable_old_edges', 'planarity_cuts')}}


def formulate(rec):
    n = rec['root']['n']
    assert n in (27, 28)
    pages = [set(map(tuple, rec['root'][f'edges_part{i}'])) for i in (1, 2)]
    assert not pages[0] & pages[1]
    assert all(0 <= x < y < n for page in pages for x, y in page)
    assert all(planes(n, E) for E in pages)
    edges = set.union(*pages)
    palette = rec['root']['colouring9']
    assert len(palette) == n and set(palette) <= set(range(9))
    assert all(palette[u] != palette[v] for u, v in edges)
    anchor = rec['anchor']
    if n == 27 and rec.get('target') == 'alpha-at-most-three':
        assert anchor is None and rec['ranked_delete_pool'] == 0
    else:
        assert (n == 27 and type(anchor) is int and 0 <= anchor < n) or (n == 28 and anchor is None)
    pairs = list(it.combinations(range(n), 2))
    sets = list(it.combinations(range(n), 4))
    if anchor is not None:
        sets += [tuple(sorted((anchor, a, b))) for a, b in pairs if anchor not in (a, b)]
    weights = collections.Counter()
    for S in sets:
        contacts = set(it.combinations(S, 2)) & edges
        if len(contacts) == 1:
            weights[contacts.pop()] += 1 if len(S) == 4 else 8
    pool = rec['ranked_delete_pool']
    assert type(pool) is int and 0 <= pool <= len(edges)
    ordered = sorted(edges, key=lambda e: (weights[e], e))
    available = set(ordered[:pool] if pool else ordered)
    assert sorted(available) == list(map(tuple, rec['deletable_old_edges']))
    frozen = edges - available
    missing = set(pairs) - edges
    # One branch variable for each removable old edge (positive means delete).
    # New labelled contacts have one selector per page, with mutual exclusion.
    delete = {e: i for i, e in enumerate(sorted(available), 1)}
    slots = {}
    top = len(delete)
    for e in sorted(missing):
        for j in range(2):
            top += 1
            slots[j, e] = top
    cnf = CNF()
    for e in sorted(missing):
        cnf.append([-slots[0, e], -slots[1, e]])

    def at_most(lits, upper):
        nonlocal top
        assert upper >= 0
        if upper < len(lits):
            f = CardEnc.atmost(lits, bound=upper, top_id=top, encoding=EncType.totalizer)
            top = max(top, f.nv)
            cnf.extend(f.clauses)

    at_most(list(delete.values()), rec['remove'])
    at_most(list(slots.values()), rec['insert'])
    for j, E in enumerate(pages):
        at_most([-delete[e] for e in sorted(E & available)] +
                [slots[j, e] for e in sorted(missing)], 3*n - 6 - len(E & frozen))
    for c in rec['proper_nine_palettes']:
        assert len(c)==n and set(c)<=set(range(9))
        assert all(c[u]!=c[v] for u,v in frozen)
        # A graph not nine-colourable has to break every displayed palette.
        # The literal is an old contact retained or a new contact on a page.
        cnf.append([-delete[e] for e in sorted(available) if c[e[0]]==c[e[1]]] +
                   [slots[j,e] for e in sorted(missing) for j in range(2) if c[e[0]]==c[e[1]]])
    for cut in rec['planarity_cuts']:
        j = cut['page']
        W = set(map(tuple, cut['edges']))
        assert j in (0, 1) and W <= pages[j] | missing and not planes(n, W)
        cnf.append([delete[e] for e in sorted(W & available)] +
                   [-slots[j, e] for e in sorted(W & missing)])
    return cnf


def main():
    p = argparse.ArgumentParser()
    p.add_argument('mode', choices=['pack', 'check'])
    p.add_argument('archive', type=Path)
    p.add_argument('--sources', nargs='+', type=Path)
    p.add_argument('--out', type=Path)
    p.add_argument('--checker', default='em-checkers/drat-trim')
    p.add_argument('--each', type=float, default=32)
    args = p.parse_args()
    if args.mode == 'pack':
        records = [make_record(case) for source in args.sources for case in sorted(source.glob('case-*'))
                   if read(case / 'status.json')['state'] == 'native-unsat']
        with gzip.GzipFile(args.archive, 'wb', mtime=0) as f:
            f.write(json.dumps(records, separators=(',', ':')).encode())
        print('packed', len(records), flush=True)
        return
    args.out.mkdir(exist_ok=True, parents=True)
    records = json.loads(gzip.decompress(args.archive.read_bytes()))
    seen = set()
    for i, rec in enumerate(records):
        k = json.dumps([rec[x] for x in ('root', 'anchor', 'ranked_delete_pool', 'insert', 'remove')], sort_keys=True)
        assert k not in seen
        seen.add(k)
        cnf = formulate(rec)
        f = args.out / f'{i:02}.cnf'
        proof = args.out / f'{i:02}.drat'
        result = args.out / f'{i:02}.txt'
        cnf.to_file(str(f))
        with Solver(name='g4', bootstrap_with=cnf.clauses, with_proof=True) as s:
            timer = threading.Timer(args.each, s.interrupt)
            timer.start()
            try:
                b = s.solve_limited(expect_interrupt=True)
            finally:
                timer.cancel()
            assert b is False, (i, b)
            z = s.get_proof() or []
        proof.write_text('\n'.join(z + ([] if z and z[-1].strip() == '0' else ['0'])) + '\n')
        r = subprocess.run([args.checker, str(f), str(proof), '-w'],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           text=True, timeout=args.each)
        result.write_text(r.stdout)
        assert r.returncode == 0 and 's VERIFIED' in r.stdout, (i, r.stdout)
        print('s VERIFIED', i, rec['root']['n'], rec['ranked_delete_pool'],
              len(rec['planarity_cuts']), cnf.nv, len(cnf.clauses), flush=True)
    print('verified properly nine-colourable edit neighbourhoods:', len(seen), flush=True)


if __name__ == '__main__':
    main()
