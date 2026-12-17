"""Profile the solver queue's ten-colour candidates (December 2026 corpus).

Reads the local solver queue (artifacts/tmp/earth-moon-queue, not in git) and the
verdict ledger, and writes profile.jsonl with one row per candidate:

  id, labelled_sha256, n, m, deficit = 6n - 12 - m, omega, maximal cliques of
  order 8, minimum degree, verdict (ledger verdict; UNKNOWN rows closed by a
  repository proof are reported as UNKNOWN-closed), size and clique number of
  the refutation core when the ledger gives one, and the exact fractional
  chromatic number with the independence number where it was computed.

Fractional values come from tools/fractional_chromatic.py (exact rational
certificates on both sides).  They were computed for every candidate with at
most 34 vertices and for 42 larger ones; pass --chif FILE.jsonl to merge them.

    python validation/lower-bound/corpus-profile/profile.py [--chif A.jsonl ...]
"""
import argparse
import json
from pathlib import Path

import networkx as nx

ROOT = Path(__file__).resolve().parents[3]
QUEUE = ROOT / "artifacts" / "tmp" / "earth-moon-queue"
LEDGER = ROOT / "validation" / "lower-bound" / "solver-verdicts" / "verdicts.jsonl"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chif", nargs="*", default=[])
    ap.add_argument("--out", default=str(Path(__file__).with_name("profile.jsonl")))
    args = ap.parse_args()
    ledger = {}
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        ledger[r["id"]] = r
    chif = {}
    for f in args.chif:
        for line in Path(f).read_text().splitlines():
            r = json.loads(line)
            if "error" not in r:
                chif[r["id"]] = r
    queue = json.loads((QUEUE / "queue.json").read_text(encoding="utf-8-sig"))
    rows = []
    for e in queue["entries"]:
        d = json.loads((QUEUE / e["input"]).read_text(encoding="utf-8-sig"))
        g = nx.Graph(); g.add_nodes_from(range(d["num_vertices"])); g.add_edges_from(map(tuple, d["edges"]))
        n, m = g.number_of_nodes(), g.number_of_edges()
        cliques = list(nx.find_cliques(g))
        v = ledger.get(e["id"], {})
        verdict = v.get("verdict", "?")
        if verdict == "UNKNOWN" and (v.get("structural_exclusion") or e.get("settled")):
            verdict = "UNKNOWN-closed"
        row = dict(id=e["id"], labelled_sha256=e["labelled_sha256"], n=n, m=m, deficit=6 * n - 12 - m,
                   omega=max(map(len, cliques)), maximal_k8=sum(1 for c in cliques if len(c) == 8),
                   min_degree=min(dict(g.degree()).values()), verdict=verdict)
        core = v.get("core_vertices")
        if core:
            h = g.subgraph(core)
            row["core_n"] = h.number_of_nodes()
            row["core_omega"] = max(map(len, nx.find_cliques(h)))
        if e["id"] in chif:
            c = chif[e["id"]]
            row["chi_f"] = c["lower"] if c["lower"] == c["upper"] else [c["lower"], c["upper"]]
            row["alpha"] = c["alpha"]
        rows.append(row)
    with open(args.out, "w") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    print(len(rows), "rows written to", args.out)


if __name__ == "__main__":
    main()
