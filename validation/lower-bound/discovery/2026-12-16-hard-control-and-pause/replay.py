#!/usr/bin/env python3
"""Replay the three hard-control certificates with the solver's evidence code and the exact fractional tool.

For each directory:
- the two layers and their rotation systems (check_split);
- the regenerated 8-colouring CNF and its DRAT refutation (check_proof, drat-trim);
- the 9-colouring;
- the 2-fold 16-colouring in fold-colouring.json, which shows chi_f <= 8;
- chi_f computed exactly by tools/fractional_chromatic.py, which must equal 8.

Usage: python validation/lower-bound/discovery/2026-12-16-hard-control-and-pause/replay.py [--drat-trim PATH]
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools import earth_moon_certificate as evidence  # noqa: E402
from tools.fractional_chromatic import fractional_chromatic  # noqa: E402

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
    proof = evidence.check_proof(folder, "non8", (nv, clauses), checker, 300)
    colours = evidence.check_colouring(n, edges, json.loads((folder / "coloring.json").read_text()), 9)
    fold = json.loads((folder / "fold-colouring.json").read_text())
    sets = [set(c) for c in fold["colours"]]
    fold_ok = (len(sets) == n and all(len(s) == fold["fold"] for s in sets)
               and all(0 <= c < fold["palette"] for s in sets for c in s)
               and all(not sets[u] & sets[v] for u, v in edges))
    frac = fractional_chromatic(n, edges)
    exact_eight = frac["exact"] and frac["lower"] == Fraction(8)
    ok = proof["status"] == "VERIFIED" and colours == 9 and fold_ok and exact_eight
    rows.append({"graph": folder.name, "n": n, "m": len(edges), "layers": layers, "non8": proof["status"],
                 "colours_used": colours, "fold_colouring_ok": fold_ok, "chi_f": str(frac["lower"]),
                 "nine_chromatic_biplanar_with_chi_f_8": ok})
    print(folder.name, n, len(edges), layers, proof["status"], colours, "fold", fold_ok, "chi_f", frac["lower"],
          "OK" if ok else "FAIL", flush=True)
print(json.dumps({"checked": len(rows), "all_ok": all(r["nine_chromatic_biplanar_with_chi_f_8"] for r in rows)}))
sys.exit(0 if all(r["nine_chromatic_biplanar_with_chi_f_8"] for r in rows) else 1)
