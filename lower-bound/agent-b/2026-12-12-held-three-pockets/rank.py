from itertools import combinations

def rank9(d):
    n = d['n']
    E = {tuple(e) for e in d['edges']}
    K = d['clique']
    assert len(K) == 8 and len(set(K)) == 8 and set(combinations(sorted(K),2)) <= E
    assert all(d['word'][u] != d['word'][v] for u,v in E)
    adj = [set() for _ in range(n)]
    for u, v in E:
        adj[u].add(v)
        adj[v].add(u)
    masks = [255 for _ in range(n)]
    U = set(range(n)) - set(K)
    for i, u in enumerate(K):
        for v in adj[u] & U:
            masks[v] &= ~(1 << i)
    def goes():
        if not U:
            return True
        u = min(U, key=lambda v:(masks[v].bit_count(),-len(adj[v]),v))
        colours = masks[u]
        U.remove(u)
        while colours:
            h = colours & -colours
            colours ^= h
            changed = [v for v in U & adj[u] if masks[v] & h]
            for v in changed:
                masks[v] ^= h
            if goes():
                return True
            for v in changed:
                masks[v] ^= h
        U.add(u)
        return False
    assert not goes()
    return E

