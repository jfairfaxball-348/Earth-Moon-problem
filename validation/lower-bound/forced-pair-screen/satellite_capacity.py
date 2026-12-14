#!/usr/bin/env python3
"""Static satellite-capacity certificates for finite simple labelled graphs.

Input graph JSON: {"n": integer, "edges": [[u,v], ...]}, labels 0..n-1.
Run: python satellite_capacity.py screen graph.json --board 0-20
Replay: python satellite_capacity.py verify graph.json certificate.json
Also: --body uses range(graph["body_n"]); --board accepts comma-separated
labels and inclusive ranges (e.g. 0,2-5,8) or an empty string.

No certificate means only that this inequality does not reject the chosen
board. The program does not search for boards, page partitions or colourings.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


def components(adj, vertices):
    rem = set(vertices)
    result = []
    while rem:
        v = min(rem)
        rem.remove(v)
        q = [v]
        for u in q:
            new = adj[u] & rem
            rem.difference_update(new)
            q.extend(new)
        result.append(sorted(q))
    return result


def screen(graph, board):
    require(isinstance(graph, dict), "graph must be an object")
    n = graph.get("n")
    require(type(n) is int and n >= 3, "this theorem requires integer n >= 3")
    E = graph.get("edges")
    require(isinstance(E, list), "edges must be an array")
    adj = [set() for _ in range(n)]
    normalized = []
    for e in E:
        require(isinstance(e, (tuple, list)) and len(e) == 2, "not an edge pair")
        u, v = e
        require(type(u) is int and type(v) is int and 0 <= u < n and 0 <= v < n and u != v,
                "invalid edge or label")
        require(v not in adj[u], "duplicate undirected edge")
        normalized.append((min(u, v), max(u, v)))
        adj[u].add(v)
        adj[v].add(u)
    board = list(board)
    require(all(type(v) is int and 0 <= v < n for v in board), "invalid board label")
    B = set(board)
    b = len(B)
    require(len(board) == b, "duplicate board label")
    eB = sum(len(adj[v] & B) for v in B) // 2
    cB = len(components(adj, B))
    satellites = components(adj, set(range(n)) - B)
    k = len(satellites)
    m = len(normalized)
    deficit = 6*n-12-m
    # Two plane graphs on fixed board labels have at most 4b-8 total
    # faces for b>=3, but one face each for each b<=2.
    universal_face_bound = 2 if b <= 2 else 4*b-8
    # Graphic-rank subadditivity yields c(P1[B])+c(P2[B]) <= b+c(G[B]).
    rank_face_bound = eB-b+cB+2
    total_face_bound = min(universal_face_bound, rank_face_bound)
    lower_bound = 2*k-total_face_bound
    return dict(
        theorem="satellite-capacity-v1",
        graph_sha256=sha256(json.dumps([n, sorted(normalized)],
                                      separators=(",", ":")).encode()).hexdigest(),
        n=n, edges=m, board=sorted(B), board_edges=eB, board_components=cB,
        satellite_components=satellites, satellite_count=k, deficit=deficit,
        board_size_face_bound=universal_face_bound, board_rank_face_bound=rank_face_bound,
        face_sum_upper_bound=total_face_bound, deficit_lower_bound=lower_bound,
        verdict="NOT-BIPLANAR" if deficit < lower_bound else "NO-CERTIFICATE",
    )


def find(n, edges):
    """Conservative ledger prefilter: scan short descending-degree prefixes."""
    if n < 3:
        return None
    edges = list(edges)
    graph = dict(n=n, edges=edges)
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    high = sorted(range(n), key=lambda v: (-deg[v], v))
    for b in range(min(24, n-1)+1):
        cert = screen(graph, high[:b])
        if cert["verdict"] == "NOT-BIPLANAR":
            return cert
    return None


def verify(n, edges, claimed):
    """Recompute a ledger proof against its labelled graph."""
    require(isinstance(claimed, dict), "certificate must be an object")
    require(isinstance(claimed.get("board"), list), "missing board labels")
    result = screen(dict(n=n, edges=list(edges)), claimed["board"])
    require(result == claimed, "certificate does not match recomputation")
    require(result["verdict"] == "NOT-BIPLANAR", "not a positive certificate")
    return result

def parse_board(raw):
    if not raw.strip():
        return []
    result = []
    for field in raw.split(","):
        match = re.fullmatch(r"\s*([0-9]+)\s*(?:-\s*([0-9]+)\s*)?", field)
        require(match is not None, "invalid board segment: " + field)
        start = int(match[1])
        stop = start if match[2] is None else int(match[2])
        require(start <= stop, "reversed board range")
        result.extend(range(start, stop+1))
    return result


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    search = sub.add_parser("screen")
    search.add_argument("graph")
    group = search.add_mutually_exclusive_group(required=True)
    group.add_argument("--board")
    group.add_argument("--body", action="store_true")
    check = sub.add_parser("verify")
    check.add_argument("graph")
    check.add_argument("certificate")
    args = parser.parse_args()
    try:
        graph = read(args.graph)
        if args.command == "verify":
            claimed = read(args.certificate)
            require(isinstance(claimed, dict), "certificate must be an object")
            require(isinstance(claimed.get("board"), list), "missing board labels")
            result = screen(graph, claimed["board"])
            require(claimed == result, "certificate does not match recomputation")
            require(result["verdict"] == "NOT-BIPLANAR", "not a positive certificate")
            print("verified satellite-capacity nonbiplanarity certificate")
        else:
            if args.body:
                b = graph.get("body_n")
                require(type(b) is int and type(graph.get("n")) is int and 0 <= b <= graph["n"],
                        "invalid or missing body_n")
                board = range(b)
            else:
                board = parse_board(args.board)
            print(json.dumps(screen(graph, board), indent=2))
    except (OSError, TypeError, ValueError) as exc:
        parser.exit(2, "error: " + str(exc) + "\n")


if __name__ == "__main__":
    main()

