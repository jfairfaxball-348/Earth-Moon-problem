"""Local search for satellite-capacity boards (lower-bound/SATELLITE_CAPACITY.md).

For a board B, keep each component S of G - B with positive gain 2 - 6|S| + e(S) + e(S,B)
(the induced-core rule of the note), then score = required_slack - slack of that core,
computed by the repository checker's own `ledger`. score > 0 is a certificate.
A heuristic search for a certificate: finding none proves nothing.
usage: board_search.py SECONDS GRAPH_JSON [GRAPH_JSON ...]
"""
import json, os, random, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "solver-verdicts"))
from satellite_capacity import ledger


def load(p):
    g = json.load(open(p))
    n = g["num_vertices"]
    E = sorted({tuple(sorted(e)) for e in g["edges"]})
    adj = [set() for _ in range(n)]
    for u, v in E:
        adj[u].add(v); adj[v].add(u)
    return n, E, adj


def core_for(n, adj, B):
    seen, keep = set(B), set(B)
    for s in range(n):
        if s in seen:
            continue
        comp, stack = [s], [s]; seen.add(s)
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in seen and w not in B:
                    seen.add(w); comp.append(w); stack.append(w)
        cs = set(comp)
        inside = sum(len(adj[u] & cs) for u in comp) // 2
        toB = sum(len(adj[u] & B) for u in comp)
        if 2 - 6 * len(comp) + inside + toB > 0:
            keep |= cs
    return keep


def score(n, E, adj, B):
    if len(B) < 1:
        return -10 ** 9, None
    keep = core_for(n, adj, B)
    if len(keep) < 3:
        return -10 ** 9, None
    d = ledger(n, [list(e) for e in E], sorted(B), sorted(keep))
    return d["required_slack"] - d["slack"], (d, sorted(B), sorted(keep))


def climb(n, E, adj, B, deadline):
    B = set(B); best, info = score(n, E, adj, B)
    improved = True
    while improved and time.time() < deadline:
        improved = False
        for v in random.sample(range(n), n):
            C = B ^ {v}
            s, i = score(n, E, adj, C)
            if s > best:
                B, best, info, improved = C, s, i, True
    return best, info


for p in sys.argv[2:]:
    random.seed(7)
    n, E, adj = load(p)
    deadline = time.time() + float(sys.argv[1])
    order = sorted(range(n), key=lambda v: -len(adj[v]))
    best = (-10 ** 9, None)
    starts = [order[:k] for k in range(1, 31)]
    while time.time() < deadline:
        if starts:
            B = starts.pop(0)
        else:
            k = random.randint(1, 40)
            pool = order[:max(k, 45)]
            B = random.sample(pool, min(k, len(pool)))
        r = climb(n, E, adj, B, deadline)
        if r[0] > best[0]:
            best = r
        if best[0] > 0:
            break
    s, info = best
    d, B, keep = info
    print(p.split("/")[-1], "best score", s, "(certificate)" if s > 0 else "", "board", len(B), "core", len(keep),
          {k: d[k] for k in ("board_m", "satellites", "face_upper", "required_slack", "slack")}, flush=True)
    if s > 0:
        json.dump({"board": B, "keep": keep, "ledger": d}, open(p.split("/")[-1] + ".board.json", "w"))
