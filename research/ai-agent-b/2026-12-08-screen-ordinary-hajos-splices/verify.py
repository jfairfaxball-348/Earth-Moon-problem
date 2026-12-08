import itertools
import json
import sys
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[2] / "ai-agent-c/2026-12-08-sparse-weighted-overlap/certificate.json"

def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))

def read_edges(rows, n):
    z = {edge(*f) for f in rows}
    assert len(z) == len(rows) and all(0 <= u < v < n for u, v in z)
    return z

def independent_at_least(adj, mask, k):
    if k == 0:
        return True
    while mask.bit_count() >= k:
        lsb = mask & -mask
        mask ^= lsb
        v = lsb.bit_length() - 1
        if independent_at_least(adj, mask & ~adj[v], k - 1):
            return True
    return False

def capacity(n, E, alpha):
    adj = [0]*n
    for u, v in E:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    assert independent_at_least(adj, (1 << n)-1, alpha)
    assert not independent_at_least(adj, (1 << n)-1, alpha+1)

def proper(n, E, w):
    assert len(w) == n and all(0 <= x < 10 for x in w)
    assert all(w[u] != w[v] for u, v in E)

q = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else DEFAULT).read_text())
A, B = q["A"], q["splice"]
assert A["n"] == 28 and B["n"] == 55
S = read_edges(A["edges"], 28)
assert len(S) == 148
capacity(28, S, 3)
proper(28, S, A["word"])

M, N = B["maps"]
p, r = map(tuple, B["source_pairs"])
assert (p, r) == ((0,7),(11,19)) and p in S and r in S
assert len(M) == len(set(M)) == len(N) == len(set(N)) == 28
assert set(M) | set(N) == set(range(55))
assert set(M) & set(N) == {M[p[0]]} == {N[r[0]]}
a, b, x = M[p[1]], N[r[1]], M[p[0]]
bridge = edge(a,b)
assert bridge == tuple(B["bridge"]) == (7,46)
U = {edge(M[u],M[v]) for u,v in S-{p}}
V = {edge(N[u],N[v]) for u,v in S-{r}}
E = read_edges(B["edges"],55)
assert E == U|V|{bridge} and len(E) == 295
assert {f for f in E if set(f) <= set(M)} == U
assert {f for f in E if set(f) <= set(N)} == V
assert {f for f in E if any(t in set(M)-{x} for t in f) and any(t in set(N)-{x} for t in f)} == {bridge}
capacity(55,E,6)
proper(55,E,B["word"])
print("VERIFIED: exact-ten 55/295 ordinary splice of two alpha-three 28/148 sources; source theorem and two-case proof close geometry")
