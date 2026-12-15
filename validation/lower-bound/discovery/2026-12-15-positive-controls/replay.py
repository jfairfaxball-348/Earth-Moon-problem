#!/usr/bin/env python3
"""Replay the positive-control certificates with the solver's evidence code only.

For each directory: the two layers and their rotation systems (check_split), the regenerated
8-colouring CNF and its DRAT refutation (check_proof, drat-trim), and the 9-colouring.
Usage: python validation/lower-bound/discovery/2026-12-15-positive-controls/replay.py [--drat-trim PATH]
"""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools import earth_moon_certificate as evidence  # noqa: E402

parser = argparse.ArgumentParser()
parser.add_argument("--drat-trim")
args = parser.parse_args()
checker = evidence.find_checker(args.drat_trim)
if checker is None:
    raise SystemExit("drat-trim not found: pass --drat-trim")
rows = []
for folder in sorted((Path(__file__).parent / "certificates").iterdir()):
    n, edges, _ = evidence.read_graph(folder / "graph.json")
    layers = evidence.check_split(n, edges, folder / "layers.json")
    nv, clauses, _, _ = evidence.colour_formula(n, edges, 8)
    proof = evidence.check_proof(folder, "non8", (nv, clauses), checker, 120)
    colours = evidence.check_colouring(n, edges, json.loads((folder / "coloring.json").read_text()), 9)
    ok = proof["status"] == "VERIFIED" and colours == 9
    rows.append({"graph": folder.name, "n": n, "m": len(edges), "layers": layers, "non8": proof["status"],
                 "colours_used": colours, "chromatic_number_9": ok})
    print(folder.name, n, len(edges), layers, proof["status"], colours, "OK" if ok else "FAIL", flush=True)
print(json.dumps({"checked": len(rows), "all_nine_chromatic_biplanar": all(r["chromatic_number_9"] for r in rows)}))
sys.exit(0 if all(r["chromatic_number_9"] for r in rows) else 1)
