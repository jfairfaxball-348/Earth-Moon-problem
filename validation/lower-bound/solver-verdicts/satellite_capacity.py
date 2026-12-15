"""Exact satellite-capacity obstruction; graph-only certificates, no split guess."""
import argparse
import json
from pathlib import Path

def _graph(n, edges):
    E = set(map(tuple, edges))
    if n < 0 or len(E) != len(edges) or not all(0 <= u < v < n for u, v in E):
        raise ValueError("not a simple labelled graph")
    return E

def components(V, E):
    adj = {u: [] for u in V}
    for u, v in E:
        if u in adj and v in adj:
            adj[u].append(v)
            adj[v].append(u)
    U = set(V)
    C = []
    while U:
        u = min(U)
        U.remove(u)
        L = [u]
        for v in L:
            for z in adj[v]:
                if z in U:
                    U.remove(z)
                    L.append(z)
        C.append(L)
    return C

def ledger(n, edges, board, keep=None):
    E = _graph(n, edges)
    V = set(range(n)) if keep is None else set(keep)
    B = set(board)
    if len(B) != len(board) or not B <= V <= set(range(n)) or len(V) < 3:
        raise ValueError("board must be a distinct vertex set of a core of order at least three")
    if keep is not None and len(V) != len(keep):
        raise ValueError("core repeats labels")
    F = {e for e in E if set(e) <= V}
    H = {e for e in F if set(e) <= B}
    k = len(components(V-B, F))
    b = len(B)
    c = len(components(B, H))
    f = min(4*b-8 if b >= 3 else 2, len(H)-b+c+2)
    required = 2*k-f
    # lunar_structure, rStation Earth–Moon paper 11 v2, §5, Theorem 2.
    # Edgeless board pages cost k; with at most one board edge at least
    # 2-len(H) pages are edgeless and the other board is a forest.
    if len(V) >= 4 and k >= 2 and len(H) <= 1:
        required = max(required, 2*k-len(H))
    return dict(n=len(V), m=len(F), board_n=b, board_m=len(H), board_components=c,
                satellites=k, face_upper=f, required_slack=required, slack=6*len(V)-12-len(F))

def verify(n, edges, proof):
    d = ledger(n, edges, proof["board"], proof.get("keep"))
    if d["slack"] >= d["required_slack"]:
        raise ValueError("board does not give a satellite-capacity obstruction")
    return d

def find(n, edges, hint=None):
    """Try a board hint and high-degree prefixes, keeping positive satellite gains."""
    if n < 3:
        return None
    E = _graph(n, edges)
    deg = [0]*n
    for u, v in E:
        deg[u] += 1
        deg[v] += 1
    order = sorted(range(n), key=lambda u: (-deg[u], u))
    shapes = [list(hint)] if hint is not None else []
    shapes.extend(order[:b] for b in range(3, min(36, n-1)+1))
    V = set(range(n))
    for board in shapes:
        B = set(board)
        if len(B) < 3 or not B <= V:
            continue
        C = components(V-B, E)
        idx = {u: j for j, U in enumerate(C) for u in U}
        m = [0]*len(C)
        for e in E:
            j = next((idx[u] for u in e if u not in B), None)
            if j is not None:
                m[j] += 1
        # Score additive excess of the capacity lower bound over actual slack.
        U = B.union(*(S for j, S in enumerate(C) if 2-6*len(S)+m[j] > 0))
        for K in (V, U):
            d = ledger(n, edges, sorted(B), sorted(K))
            if d["required_slack"] > d["slack"]:
                r = {"board": sorted(B)}
                if K != V:
                    r["keep"] = sorted(K)
                return r
    return None

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("--prefix", type=int)
    p.add_argument("--proof", type=Path)
    a = p.parse_args()
    D = json.loads(a.source.read_text())
    n = D.get("n", D.get("num_vertices"))
    if a.proof:
        r = json.loads(a.proof.read_text())
    elif a.prefix is not None:
        r = {"board": list(range(a.prefix))}
    else:
        r = find(n, D["edges"])
    if r is None:
        print("NO-CERTIFICATE")
    else:
        try:
            print(json.dumps({"proof": r, "ledger": verify(n, D["edges"], r)}, sort_keys=True))
        except ValueError:
            print(json.dumps({"verdict": "NO-CERTIFICATE", "ledger": ledger(n, D["edges"], r["board"], r.get("keep"))}))
