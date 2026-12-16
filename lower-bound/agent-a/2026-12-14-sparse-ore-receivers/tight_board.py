#!/usr/bin/env python3
"""Check a supplied tight-board/private-satellite separation certificate.

Run: python tight_board.py GRAPH.json HUB.json
HUB.json gives {"board": [...], "private": [...], "guard": g}.
A positive result proves nonbiplanarity; failure to certify proves nothing.
"""
import json
from pathlib import Path
import sys


def screen(graph, labels):
    n = graph["n"]
    raw = graph["edges"]
    assert type(n) is int and n >= 3
    edges = set()
    for u, v in raw:
        assert type(u) is int and type(v) is int and 0 <= u < n and 0 <= v < n and u != v
        edges.add(tuple(sorted((u, v))))
    assert len(edges) == len(raw)

    B, W = set(labels["board"]), set(labels["private"])
    g = labels["guard"]
    b, s = len(B), len(W)
    assert len(labels["board"]) == b and len(labels["private"]) == s
    assert B.isdisjoint(W) and B | W <= set(range(n)) and g in B and b >= 4 and s >= 2

    base = sum(u in B and v in B for u, v in edges)
    X = W | {g}
    cone = sum(u in X and v in X for u, v in edges)
    touches = set()
    for u, v in edges:
        if u in W and v in B - {g}:
            touches.add(u)
        if v in W and u in B - {g}:
            touches.add(v)
    db = 6*b-12-base
    dc = 6*(s+1)-12-cone
    return {"board_deficit": db, "receiver_deficit": dc, "tapped_private_sites": len(touches),
            "verdict": "NOT-BIPLANAR" if 0 <= db <= 1 and 0 <= dc and len(touches) > dc+4
            else "NO-CERTIFICATE"}


if __name__ == "__main__":
    G, H = (json.loads(Path(f).read_text()) for f in sys.argv[1:3])
    print(json.dumps(screen(G, H), indent=2))
