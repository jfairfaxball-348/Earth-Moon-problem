#!/usr/bin/env python3
"""Replay both planarity and chromatic clauses, then check the static proof."""

import argparse
import itertools as it
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import networkx as nx

from shared_star import at


def proper(word, n, E):
    return (len(word) == n and all(isinstance(c, int) and 0 <= c < 9 for c in word)
            and all(word[u] != word[v] for u, v in E))


def check_neighbors(data):
    n = data['n']
    P = [set(map(tuple, p)) for p in data['pages']]
    base = set.union(*P)
    expected = set()
    for j, page in enumerate(P):
        G = nx.Graph(sorted(P[1 - j]))
        G.add_nodes_from(range(n))
        for e in sorted(page):
            G.add_edge(*e)
            if nx.is_planar(G):
                expected.add((j, e))
            G.remove_edge(*e)
    assert expected == {(r['source_page'], tuple(r['transfer'])) for r in data['transfers']}
    for r in data['transfers']:
        assert r['conclusion'] == 'all menus nine'
        j, e, w = r['source_page'], tuple(r['transfer']), r['word']
        assert proper(w, n, base)
        change = [p.copy() for p in P]
        change[j].remove(e)
        change[1 - j].add(e)
        for page in change:
            G = nx.Graph(sorted(page))
            G.add_nodes_from(range(n))
            assert nx.is_planar(G)
            for u, v in it.combinations(range(n), 2):
                if w[u] != w[v]:
                    continue
                assert (u, v) not in base
                G.add_edge(u, v)
                assert not nx.is_planar(G)
                G.remove_edge(u, v)
    print(n, len(expected), 'legal one-edge transfers and all chord additions have checked nine-words')


def check(data, drat):
    if 'transfers' in data:
        check_neighbors(data)
        return
    n = data['n']
    P = [set(map(tuple, raw)) for raw in data['pages']]
    assert not P[0] & P[1]
    base = set.union(*P)
    options = []
    for page, alleged in zip(P, data['menu'], strict=True):
        graph = nx.Graph(sorted(page))
        graph.add_nodes_from(range(n))
        assert nx.is_planar(graph)
        actual = set()
        for u, v in it.combinations(range(n), 2):
            if (u, v) in base:
                continue
            graph.add_edge(u, v)
            if nx.is_planar(graph):
                actual.add((u, v))
            graph.remove_edge(u, v)
        assert actual == set(map(tuple, alleged))
        options.append(actual)
    if data['conclusion'] == 'all menus nine':
        assert proper(data['word'], n, base | set.union(*options))
        print(n, tuple(map(len, P)), tuple(map(len, options)), 'entire menu has a checked nine-word')
        return
    assert data['conclusion'] == 'exhausted'
    ix = [{e: v for v, e in enumerate(sorted(options[j]), 1 + sum(map(len, options[:j])))} for j in range(2)]
    clauses = [[-ix[0][f], -ix[1][f]] for f in sorted(options[0] & options[1])]
    for cut in data['cuts']:
        if 'word' in cut:
            w = cut['word']
            assert proper(w, n, base)
            clauses.append([x for page in ix for (u, v), x in page.items() if w[u] == w[v]])
        else:
            j = cut['page']
            E = set(map(tuple, cut['obstruction']))
            assert E <= P[j] | options[j] and not nx.is_planar(nx.Graph(sorted(E)))
            assert E & options[j]
            clauses.append([-ix[j][f] for f in sorted(E & options[j])])
    with TemporaryDirectory() as d:
        formula = Path(d) / 'clauses.cnf'
        proof = Path(d) / 'proof.drat'
        formula.write_text(f'p cnf {sum(map(len, options))} {len(clauses)}\n' +
                           ''.join(' '.join(map(str, c)) + ' 0\n' for c in clauses))
        proof.write_text('\n'.join(data['proof']) + '\n')
        run = subprocess.run([drat, formula, proof], capture_output=True, text=True, check=True)
        assert 's VERIFIED' in run.stdout, run.stdout
    print(n, tuple(map(len, P)), tuple(map(len, options)), len(clauses), 'clauses with checked DRAT')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('drat', type=Path)
    parser.add_argument('data', nargs='+', type=Path)
    args = parser.parse_args()
    for path in args.data:
        check(at(path) if path.suffix == '.b64' else json.loads(path.read_text()), args.drat.resolve())
