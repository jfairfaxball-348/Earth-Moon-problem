"""Rebuild verdicts.jsonl, the evidence archives and the README counts from a solver queue.

    python ledger.py QUEUE [--drat-trim PATH] [--replay-seconds 900]

Every verdict is checked again here, from the evidence files and not from the run's own report:

- NOT-BIPLANAR: the CNF is regenerated from the labelled graph and its obstruction list, each
  obstruction is checked, and drat-trim replays the refutation. `core_vertices` are the vertices
  of the obstructions in drat-trim's unsatisfiable core. The graph they induce already has no
  planar split. If the core uses the edge-count bounds, it is the whole graph. A replay here has a
  time limit. Past it the row rests on the run's own drat-trim replay of the same two files, matched
  by hash, and `core_vertices` is the whole graph because no smaller core was extracted.
- NINE-COLOURABLE: the colouring in the row is checked to be proper.
- SPLIT: the layers are checked by `earth_moon_certificate.check_split`.
- Anything else is UNKNOWN. A graph closed by a geometric proof without a DRAT refutation is also
  UNKNOWN, and its row names that proof under `structural_exclusion`. Two exceptions are the owner's:
  the ten switch assemblies in structural.json, and graphs over satellite capacity, are NOT-BIPLANAR
  with evidence type `structural`.

Replays are remembered in QUEUE/ledger-cache.json by graph, formula and proof hashes.
"""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
import gzip
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import earth_moon_certificate as evidence  # noqa: E402

ARCHIVE_LIMIT = 20 * 10**6
PROOF_FILES = ("graph.json", "obstructions.json", "nonbiplanar.cnf", "nonbiplanar.drat")


def replay(attempt, checker, cache, seconds):
    """Replay one refutation. Returns its hashes, drat-trim's status and the core's vertices."""
    key = " ".join(evidence.digest(attempt / name) for name in PROOF_FILES)
    if key in cache and (cache[key]["status"] != "CHECKER_TIMEOUT" or cache[key]["limit"] >= seconds):
        return key, cache[key]
    n, edges, _ = evidence.read_graph(attempt / "graph.json")
    rows, universe = evidence.read_json(attempt / "obstructions.json"), set(edges)
    rows = [evidence.validate_obstruction(n, edges, row, universe) for row in rows]
    places = []
    n_vars, clauses = evidence.partition_formula(n, edges, rows, places)
    result = {"cnf_sha256": evidence.check_dimacs(attempt / "nonbiplanar.cnf", n_vars, clauses),
              "proof_sha256": evidence.digest(attempt / "nonbiplanar.drat")}
    supports = {}
    for clause, used in zip(clauses, places, strict=True):
        clause = frozenset(clause)
        if used is not None and (clause not in supports or len(used) < len(supports[clause])):
            supports[clause] = used
    with tempfile.TemporaryDirectory() as scratch:
        core = Path(scratch) / "core.cnf"
        command = [str(checker), str(attempt / "nonbiplanar.cnf"), str(attempt / "nonbiplanar.drat"),
                   "-I", "-t", str(2 * seconds), "-c", str(core)]
        try:
            done = subprocess.run(command, capture_output=True, text=True, errors="replace",
                                  timeout=seconds)
        except subprocess.TimeoutExpired:
            return key, dict(result, status="CHECKER_TIMEOUT", limit=seconds)
        if not evidence.checker_accepts(done, clauses):
            return key, dict(result, status="REJECTED")
        vertices = set()
        if done.returncode:  # an empty clause in the formula: its rule alone refutes the graph
            empty = [used for clause, used in zip(clauses, places) if not clause]
            vertices = min(empty, key=lambda used: len(used) if used is not None else n + 1)
            if vertices is None:
                vertices = {v for e in edges for v in e}
        for line in core.read_text().splitlines() if not done.returncode else ():
            if not line or line[0] in "cp":
                continue
            clause = frozenset(map(int, line.split()[:-1]))
            if clause in supports:
                vertices |= supports[clause]
            else:  # an edge-count clause: the argument needs the whole graph
                vertices = {v for e in edges for v in e}
                break
    result.update(status="VERIFIED", core_vertices=sorted(vertices),
                  replayed_utc=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ"))
    return key, result


def archive(name, attempt, limit=ARCHIVE_LIMIT):
    """Pack a refutation so that `earth_moon_solver.py verify` can replay it after unpacking."""
    target = HERE / "evidence" / f"{name}.tar.gz"
    body = io.BytesIO()
    with gzip.GzipFile(fileobj=body, mode="wb", mtime=0) as packed, \
            tarfile.open(fileobj=packed, mode="w") as tar:
        for file in PROOF_FILES:
            data = (attempt / file).read_bytes()
            info = tarfile.TarInfo(f"{name}/{file}")
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
            if body.tell() > limit:
                return None
    if len(body.getvalue()) > limit:
        return None
    if not target.is_file() or target.read_bytes() != body.getvalue():
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(body.getvalue())
    return target.relative_to(HERE).as_posix()


def proof_vertices(proof):
    """The vertices a link, contact, forced-pair or satellite proof talks about."""
    used = {v for key in ("density", "direct", "s", "side", "vertices", "support", "board")
            for v in proof.get(key, ())}
    used.update(v for group in (*proof.get("cliques", ()), *proof.get("branches", {}).values()) for v in group)
    used.update(map(int, proof.get("branches", ())))
    used.update(proof[key] for key in ("root", "a", "b") if key in proof)
    for leg in proof.get("legs", ()):
        used.update((leg["a"], leg["b"], *leg.get("vertices", ())))
    return sorted(used)


def screened():
    """The pre-screen's proofs by labelled hash, after its own checker has replayed them."""
    path = HERE / "prescreen.jsonl.gz"
    if not path.is_file():
        return {}
    subprocess.run([sys.executable, "-S", str(HERE / "prescreen.py"), "verify"], check=True,
                   stdout=subprocess.DEVNULL)
    return {row["sha256"]: row for row in map(json.loads, gzip.decompress(path.read_bytes()).splitlines())}


def attempts(home):
    return sorted((a for a in home.iterdir() if (a / "result.json").is_file()),
                  key=lambda path: int(path.name.split("-")[0])) if home.is_dir() else []


def judge(directory, entry, keep, checker, cache, seconds):
    """The ledger row for one graph, and the replay it used, if any, as a cache item."""
    used = {}
    row = _judge(directory, entry, keep, checker, cache, seconds, used)
    return row, used


def _judge(directory, entry, keep, checker, cache, seconds, used):
    graph = directory / entry["input"]
    if evidence.digest(graph) != entry["input_sha256"]:
        raise ValueError(f"{entry['id']}: input changed")
    n, edges, _ = evidence.read_graph(graph)
    tries = attempts(directory / "attempts" / entry["id"])
    reports = [evidence.read_json(a / "result.json") for a in tries]
    row = {"id": entry["id"], "labelled_sha256": entry["labelled_sha256"], "n": n, "m": len(edges),
           "origins": [{k: o[k] for k in ("path", "record", "name", "labelled_sha256") if k in o
                        and not (k == "labelled_sha256" and o[k] == entry["labelled_sha256"])}
                       for o in entry["origins"]],
           "verdict": "UNKNOWN",
           "budget": {"attempts": len(tries),
                      "search_seconds": round(sum(r.get("search_seconds") or 0 for r in reports)),
                      "longest_budget_seconds": max((r.get("budget_seconds") or 0 for r in reports), default=0)}}
    if "settled" in entry:
        row["structural_exclusion"] = entry["settled"]["source"]
    if not reports:
        return dict(row, evidence={"type": "none"})
    attempt, report = tries[-1], reports[-1]
    if evidence.read_graph(attempt / "graph.json")[:2] != (n, edges):
        raise ValueError(f"{entry['id']}: the attempt searched another graph")
    layers, colouring = attempt / "layers.json", attempt / "coloring.json"
    split = layers.is_file() and evidence.check_split(n, edges, layers)
    word = evidence.read_json(colouring) if colouring.is_file() else None
    if word and evidence.check_colouring(n, edges, word, 10) <= 9:
        return dict(row, verdict="NINE-COLOURABLE",
                    evidence=dict({"type": "nine-colouring", "colouring": "".join(map(str, word))},
                                  **({"planar_split": split} if split else {})))
    if split:
        return dict(row, verdict="SPLIT", evidence={"type": "planar split", "layers": split,
                                                    "attempt": f"{entry['id']}/{attempt.name}"})
    if report["verdict"] != "NOT_BIPLANAR":
        return dict(row, evidence={"type": "none", "search": report.get("search")})
    home, mapping, core_edges = attempt, list(range(n)), None
    if (attempt / "core.json").is_file():
        link = evidence.read_json(attempt / "core.json")
        home, mapping = (attempt / link["attempt"]).resolve(), link["map"]
        if evidence.digest(home / "graph.json") != link["graph_sha256"]:
            raise ValueError(f"{entry['id']}: the core graph changed")
        core_n, core_edges, _ = evidence.read_graph(home / "graph.json")
        evidence.check_embedding(n, edges, core_n, core_edges, mapping)
        core_edges = sorted(sorted((mapping[a], mapping[b])) for a, b in core_edges)
    if not (home / "nonbiplanar.drat").is_file():
        return dict(row, evidence={"type": "none", "note": "edge count or literal K9, no DRAT refutation"})
    key, found = replay(home, checker, cache, seconds)
    used[key] = found
    note = {"type": "drat", "attempt": f"{home.parent.name}/{home.name}", "drat_trim": found["status"],
            "cnf_sha256": found["cnf_sha256"], "proof_sha256": found["proof_sha256"]}
    vertices = found.get("core_vertices")
    if found["status"] == "VERIFIED":
        note["replayed_utc"] = found["replayed_utc"]
    else:
        earlier = evidence.read_json(home / "result.json")["proofs"]["nonbiplanar"]
        if (found["status"] != "CHECKER_TIMEOUT" or earlier["status"] != "VERIFIED"
                or any(earlier[name] != found[name] for name in ("cnf_sha256", "proof_sha256"))):
            return dict(row, evidence=note)
        note.update(drat_trim="VERIFIED", replayed_by="the run", core_extracted=False)
        vertices = range(len(mapping))
    if home != attempt:
        note["core_map"] = mapping
    if keep:
        whole = home != attempt and next(
            (a for a in reversed(tries) if (a / "nonbiplanar.drat").is_file()), None)
        # A small core is harder to refute than its graph. Where its proof is large and there is an
        # earlier one for the whole graph, commit that instead.
        note["archive"] = archive(home.parent.name if home != attempt else entry["id"], home,
                                  ARCHIVE_LIMIT // 4 if whole else ARCHIVE_LIMIT)
        if note["archive"] is None and whole:
            key, found = replay(whole, checker, cache, seconds)
            used[key] = found
            if found["status"] == "VERIFIED":
                note["whole_graph_archive"] = archive(entry["id"], whole)
    row.update(verdict="NOT-BIPLANAR", evidence=note, core_vertices=sorted(mapping[v] for v in vertices))
    if core_edges is not None and len(core_edges) < len(edges):
        row["core_edges"] = core_edges
    return row


def structural_rows():
    for row in evidence.read_json(HERE / "structural.json"):
        yield {"id": Path(row["graph"]).stem, "labelled_sha256": row["labelled_sha256"],
               "n": row["vertices"], "m": row["edges"], "origins": [{"path": row["graph"], "record": "$"}],
               "verdict": "NOT-BIPLANAR", "budget": {"attempts": 0, "search_seconds": 0,
                                                     "longest_budget_seconds": 0},
               "evidence": {"type": "structural", "proof": row["proof"], "text": row["proof_text"],
                            "replay": row["replay"], "replayed_utc": row["replayed_utc"]},
               "core_vertices": row["refuted_core_vertices"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("queue", type=Path)
    parser.add_argument("--drat-trim", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--replay-seconds", type=int, default=900)
    args = parser.parse_args()
    checker = evidence.find_checker(args.drat_trim)
    if checker is None:
        raise SystemExit("drat-trim is needed to replay the refutations")
    queue = evidence.read_json(args.queue / "queue.json")
    extra = args.queue / "ledger-extra.json"  # graphs searched outside the queue, in the same form
    later = {key for refresh in queue.get("refreshes", []) for key in refresh["added"]}
    work = [(args.queue, entry, entry["id"] in later) for entry in queue["entries"]]
    if extra.is_file():
        outside = evidence.read_json(extra)
        work += [(args.queue / outside["directory"], entry, True) for entry in outside["entries"]]
    store = args.queue / "ledger-cache.json"
    cache = evidence.read_json(store) if store.is_file() else {}
    rows = [None] * len(work)
    with ProcessPoolExecutor(args.workers) as pool:
        jobs = {pool.submit(judge, *job, checker, cache, args.replay_seconds): i for i, job in enumerate(work)}
        for done, job in enumerate(as_completed(jobs), 1):
            rows[jobs[job]], used = job.result()
            cache.update(used)
            if done % 50 == 0 or done == len(jobs):
                evidence.write_json(store, cache)
                print(f"{done} of {len(jobs)}", file=sys.stderr, flush=True)
    proofs = screened()
    for row in rows:
        found = proofs.get(row["labelled_sha256"])
        if found and row["verdict"] == "UNKNOWN":
            if found["method"] == "satellite-capacity":
                row.pop("structural_exclusion", None)
                row.update(verdict="NOT-BIPLANAR", core_vertices=found["proof"].get("keep", list(range(row["n"]))), evidence={
                    "type": "structural", "proof": "satellite capacity", "board": found["proof"]["board"],
                    "text": "lower-bound/SATELLITE_CAPACITY.md",
                    "replay": ["python validation/lower-bound/solver-verdicts/prescreen.py verify"]})
            else:
                row["structural_exclusion"] = ("validation/lower-bound/solver-verdicts/prescreen.py "
                                               f"prescreen.jsonl.gz [{found['method']}]")
                row["structural_vertices"] = proof_vertices(found["proof"])
    rows += structural_rows()
    (HERE / "verdicts.jsonl").write_text("".join(json.dumps(row, separators=(",", ":")) + "\n" for row in rows),
                                         encoding="utf-8", newline="\n")
    groups = {"Queued 10 December": rows[:len(queue["entries"]) - len(later)],
              "Added by refresh": [r for r in rows if r["id"] in later],
              "Run separately": rows[len(queue["entries"]):]}
    names = ("SPLIT", "NOT-BIPLANAR", "NINE-COLOURABLE", "UNKNOWN")
    lines = ["| Graphs | " + " | ".join(names) + " | UNKNOWN, but closed by a geometric proof |",
             "| --- |" + " ---: |" * (len(names) + 1)]
    for label, group in [*groups.items(), ("All", rows)]:
        count = Counter(r["verdict"] for r in group)
        closed = sum(r["verdict"] == "UNKNOWN" and "structural_exclusion" in r for r in group)
        lines.append(f"| {label} | " + " | ".join(str(count[name]) for name in names) + f" | {closed} |")
    page = (HERE / "README.md").read_text(encoding="utf-8")
    head, tail = page.split("<!-- counts -->")[0], page.split("<!-- /counts -->")[1]
    stamp = datetime.now(timezone.utc).strftime("%d %B %Y, %H:%M UTC").lstrip("0")
    (HERE / "README.md").write_text(
        f"{head}<!-- counts -->\nUpdated {stamp}.\n\n" + "\n".join(lines) + f"\n<!-- /counts -->{tail}",
        encoding="utf-8", newline="\n")
    print("\n".join(lines))
    splits = [r["id"] for r in rows if r["verdict"] == "SPLIT"]
    if splits:
        print("SPLIT WITHOUT A NINE-COLOURING: stop, replay independently and tell the owner:", splits)
    print("not replayed:", [(r["id"], r["evidence"]["drat_trim"]) for r in rows
                            if r["verdict"] == "UNKNOWN" and "drat_trim" in r["evidence"]],
          "\nresting on the run's own replay:", sum("replayed_by" in r["evidence"] for r in rows))


if __name__ == "__main__":
    main()
