"""Independent exact k-colourability by DSATUR-style backtracking (no SAT).

colourable(n, edges, k) returns a proper k-colouring or None after an
exhaustive search.  Symmetry: a new colour is only ever the next unused one.
Intended for donor-sized graphs (<= ~30 vertices).
"""
import json, sys

def colourable(n, edges, k, limit=None):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        if a != b:
            adj[a].add(b); adj[b].add(a)
    col = [-1] * n
    nodes = [0]
    def pick():
        best, bs, bd = -1, -1, -1
        for v in range(n):
            if col[v] < 0:
                s = len({col[u] for u in adj[v] if col[u] >= 0})
                d = len(adj[v])
                if s > bs or (s == bs and d > bd):
                    best, bs, bd = v, s, d
        return best
    def rec(used):
        nodes[0] += 1
        if limit and nodes[0] > limit:
            raise TimeoutError
        v = pick()
        if v < 0:
            return True
        forb = {col[u] for u in adj[v]}
        for c in range(min(used + 1, k)):
            if c not in forb:
                col[v] = c
                if rec(max(used, c + 1)):
                    return True
                col[v] = -1
        return False
    ok = rec(0)
    return (list(col) if ok else None), nodes[0]

def proper(edges, col):
    return all(col[a] != col[b] for a, b in edges)

if __name__ == '__main__':
    g = json.load(open(sys.argv[1])); k = int(sys.argv[2])
    c, nodes = colourable(g['n'], g['edges'], k)
    print('k', k, 'colourable' if c else 'NOT colourable (exhaustive)', 'nodes', nodes)
    if c: assert proper(g['edges'], c); print(c)
