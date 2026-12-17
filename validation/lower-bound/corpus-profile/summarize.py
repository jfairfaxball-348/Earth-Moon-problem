"""Print the corpus statistics quoted in lower-bound/PROOF_MAP.md from profile.jsonl.

    python validation/lower-bound/corpus-profile/summarize.py
"""
import json
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

rows = [json.loads(l) for l in Path(__file__).with_name("profile.jsonl").read_text().splitlines()]
print(len(rows), "candidates; verdicts", dict(Counter(r["verdict"] for r in rows)))

by = defaultdict(Counter)
for r in rows:
    by[r["omega"]][r["verdict"]] += 1
print("clique number by verdict:", {k: dict(v) for k, v in sorted(by.items())})
cores = [r for r in rows if "core_omega" in r]
print("refutation cores:", len(cores), "of which contain K8:", sum(r["core_omega"] >= 8 for r in cores))
ratio = sorted(r["m"] / (6 * r["n"] - 12) for r in rows)
print("edge ratio m/(6n-12): min %.3f, median %.3f; at least 0.9 for %d"
      % (ratio[0], ratio[len(ratio) // 2], sum(x >= 0.9 for x in ratio)))

measured = [r for r in rows if "chi_f" in r and r["verdict"] != "NINE-COLOURABLE"]
def lo(r): return Fraction(r["chi_f"] if isinstance(r["chi_f"], str) else r["chi_f"][0])
def hi(r): return Fraction(r["chi_f"] if isinstance(r["chi_f"], str) else r["chi_f"][1])
print("fractional chromatic number measured for", len(measured), "ten-colour candidates:")
print("  chi_f > 9:", sum(lo(r) > 9 for r in measured),
      " chi_f = 9:", sum(lo(r) == hi(r) == 9 for r in measured),
      " chi_f < 9:", sum(hi(r) < 9 for r in measured),
      " smallest:", min(hi(r) for r in measured))
t = defaultdict(Counter)
for r in measured:
    t[">9" if lo(r) > 9 else "<=9"][r["verdict"]] += 1
print("  verdicts by class:", {k: dict(v) for k, v in t.items()})
print("open K8-free candidates:")
for r in rows:
    if r["omega"] <= 7 and r["verdict"] == "UNKNOWN":
        print("  ", r["id"], r["n"], r["m"], "chi_f", r.get("chi_f", "not computed"), "alpha", r.get("alpha", "-"))
