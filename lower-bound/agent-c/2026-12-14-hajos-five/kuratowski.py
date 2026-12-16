"""Store subdivisions as edge masks and verify them by suppressing degree two."""

from itertools import combinations
from pathlib import Path
import gzip
import json

import networkx as nx


def code(edges):
    return hex(sum(1 << (b * (b - 1) // 2 + a) for a, b in edges))


def subdivision(edges, mask):
    used = set()
    D = {}
    for a, b in edges:
        if mask & (1 << (b * (b - 1) // 2 + a)):
            used.add((a, b))
            D.setdefault(a, set()).add(b)
            D.setdefault(b, set()).add(a)
    assert int(code(used), 16) == mask
    for x in sorted(D):
        if len(D[x]) == 2:
            a, b = D.pop(x)
            assert a != b and a not in D[b]
            D[a].remove(x)
            D[b].remove(x)
            D[a].add(b)
            D[b].add(a)
    if len(D) == 5:
        assert all(D[x] == set(D) - {x} for x in D)
    else:
        assert len(D) == 6
        left = D[min(D)]
        right = set(D) - left
        assert (
            len(left) == 3
            and all(D[x] == right for x in left)
            and all(D[x] == left for x in right)
        )


class Obstructions:
    def __init__(self, generate):
        self.path = Path(__file__).with_name("subdivisions.json.gz")
        self.generate = generate
        self.table = (
            {} if generate else json.loads(gzip.decompress(self.path.read_bytes()))
        )
        self.used = set()

    def nonplanar(self, edges):
        key = code(edges)
        if key not in self.table:
            g = nx.Graph(sorted(edges))
            ok, cert = nx.check_planarity(g, counterexample=self.generate)
            if ok:
                return False
            assert self.generate
            self.table[key] = code({tuple(sorted(e)) for e in cert.edges})
        subdivision(edges, int(self.table[key], 16))
        self.used.add(key)
        return True

    def finish(self):
        assert set(self.table) == self.used
        if self.generate:
            raw = json.dumps(self.table, sort_keys=True, separators=(",", ":")).encode()
            self.path.write_bytes(gzip.compress(raw, mtime=0))
        print(len(self.table), "Kuratowski subdivisions checked")
