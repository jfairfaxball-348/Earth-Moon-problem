"""Best partial split per graph (fewest edges left unplaced), read-only."""
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

Q = Path(__file__).resolve().parent
def load(p):
    return json.loads(p.read_text(encoding="utf-8-sig"))
rows = []
for e in load(Q / "queue.json")["entries"]:
    best, last, tries, source = None, None, [], None
    for a in sorted((Q / "attempts" / e["id"]).iterdir(), key=lambda p: int(p.name)):
        if not (a / "result.json").is_file():
            continue
        last = load(a / "result.json")
        options = []
        u = last.get("progress", {}).get("anneal", {}).get("best_uncovered")
        if u is not None:
            tries.append((last["budget_seconds"], u)); options.append((u, "search"))
        part = last.get("supplied_partial_layer_edge_counts")
        if part:
            options.append((e["edges"] - sum(part), "supplied"))
        for o in options:
            if best is None or o[0] < best[0]:
                best = o
    rows.append(dict(id=e["id"], n=e["vertices"], m=e["edges"], best=best, tries=tries,
                     verdict=last["verdict"] if last else "PENDING", orig=e["documented_open"],
                     non9=(last or {}).get("proofs", {}).get("non9", {}).get("status")))
open_ = [r for r in rows if r["verdict"] == "UNKNOWN" and r["non9"] == "VERIFIED"]
dead = [r for r in rows if r["verdict"] == "NOT_BIPLANAR"]
for name, group in (("open, needs 10", open_), ("ruled out", dead)):
    known = [r for r in group if r["best"]]
    c = Counter(r["best"][0] for r in known)
    print(name, len(group), "measured", len(known), "median", median(r["best"][0] for r in known))
    print("   unplaced:count", dict(sorted(c.items())[:15]))
print("ruled-out share by best unplaced (all non-9-coloured graphs measured):")
t = defaultdict(Counter)
for r in rows:
    if r["best"] and r["verdict"] in ("UNKNOWN", "NOT_BIPLANAR"):
        t[r["best"][0]][r["verdict"]] += 1
for k in sorted(t)[:12]:
    print("  ", k, dict(t[k]))
print("closest open:")
for r in sorted((r for r in open_ if r["best"]), key=lambda r: (r["best"][0], r["m"]))[:30]:
    print("  ", r["id"], f'{r["n"]}v {r["m"]}e', "limit", 6 * r["n"] - 12, "best", r["best"], r["tries"])
print("originals:", [(r["id"], r["best"], r["tries"]) for r in rows if r["orig"] and r["verdict"] == "UNKNOWN"])
