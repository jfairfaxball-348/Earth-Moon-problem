"""Build verdicts.jsonl for a folder of candidate inputs from solver output directories.

Each solver run directory holds summary.json (earth_moon_solver.py check). Later
directories override earlier ones for the same input name, so dedicated reruns of
undecided candidates replace their first verdict. Each row pins the input, the CNF and
the proof by SHA-256, so a replay can be compared with the committed table.

usage: verdict_table.py CANDIDATE_DIR OUT_JSONL RUN_DIR [RUN_DIR ...]
"""
import hashlib, json, os, sys

cand_dir, out, runs = sys.argv[1], sys.argv[2], sys.argv[3:]
names = sorted(f for f in os.listdir(cand_dir) if f.endswith(".json"))
rows = {}
for run in runs:
    for r in json.load(open(os.path.join(run, "summary.json"))):
        name = os.path.basename(r["source"]) if "source" in r else r["directory"].split("-", 1)[1] + ".json"
        proofs = {k: dict(status=v.get("status"), cnf_sha256=v.get("cnf_sha256"), proof_sha256=v.get("proof_sha256"))
                  for k, v in r.get("proofs", {}).items()}
        rows[name] = dict(input=name, vertices=r["vertices"], edges=r["edges"], verdict=r["verdict"],
                          search=r.get("search"), search_seconds=r.get("search_seconds"),
                          obstruction_counts=r.get("obstruction_counts"), proofs=proofs,
                          run=os.path.basename(os.path.normpath(run)) + "/" + r["directory"])
with open(out, "w") as f:
    for n in names:
        row = rows.get(n, dict(input=n, verdict="NOT_RUN"))
        row["input_sha256"] = hashlib.sha256(open(os.path.join(cand_dir, n), "rb").read()).hexdigest()
        f.write(json.dumps(row) + "\n")
counts = {}
for n in names:
    v = rows.get(n, {}).get("verdict", "NOT_RUN")
    ok = all(p["status"] == "VERIFIED" for p in rows.get(n, {}).get("proofs", {}).values()) if v == "NOT_BIPLANAR" else None
    key = v + (" (proof VERIFIED)" if ok else " (proof NOT verified)" if ok is False else "")
    counts[key] = counts.get(key, 0) + 1
print(len(names), "candidates:", counts)
