"""Give every unresolved graph a short burst of placement attempts, smallest first.

  pythonw scan-place.py [SECONDS [LIMIT]]

One search per different graph (cores stand in for their members, as in the queue). Results are
appended to place/scan/results.jsonl, so a rerun carries on where it stopped. A graph that gets
to 0 has a split: it is rebuilt and checked by the normal evidence code, then tested for nine
colours, before LOWER-BOUND-EVIDENCE.json is written. Any other number only helps choose where
to work; it never rules a graph out. Creating STOP ends the scan.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from types import SimpleNamespace
import json
import os
import subprocess
import sys
import time
import traceback

QUEUE = Path(__file__).resolve().parent
spec = spec_from_file_location("run_place", QUEUE / "run-place.py")
rp = module_from_spec(spec)
spec.loader.exec_module(rp)
ev, queue, solver = rp.ev, rp.queue, rp.solver
import earth_moon_cores as cores  # noqa: E402

sys.executable = str(rp.REPO / ".venv" / "Scripts" / "python.exe")  # for solver workers
SCAN = QUEUE / "place" / "scan"


def proof_home(unit):
    for attempt in reversed(queue.attempts(QUEUE, unit)):
        result = attempt / "result.json"
        if result.is_file() and ev.read_json(result).get("proofs", {}).get("non9", {}).get(
                "status") == "VERIFIED":
            return attempt
    return None


def units():
    entries = ev.read_json(QUEUE / "queue.json")["entries"]
    by_id, store, out = {e["id"]: e for e in entries}, cores.Cores(QUEUE), {}
    for entry in entries:
        if (queue.latest(QUEUE, entry) or {}).get("verdict", "PENDING") in queue.RETRYABLE:
            core = store.shared(entry["id"])
            unit = entry if core is None else store.unit(core, by_id)
            out[unit["id"]] = unit
    return sorted(out.values(), key=lambda u: (u["vertices"], u["edges"], u["id"]))


def settled(unit):
    ids = list(unit["core"]["members"]) if "core" in unit else [unit["id"]]
    return all((queue.latest(QUEUE, {"id": i}) or {}).get("verdict", "PENDING") not in queue.RETRYABLE
               for i in ids)


def burst(unit, base):
    """Run place.exe on one graph. Returns its report, or None if STOP appeared."""
    n, edges, _ = ev.read_graph(QUEUE / unit["input"])
    scale = max(1.0, n / 65)
    lengths = f"{3e7 * scale:.0f}" + (f",{3e8 * scale:.0f}" if n <= 200 else "")
    seconds = base * max(1.0, n / 80) ** 0.5
    graph, out = SCAN / "graph.txt", SCAN / f"{unit['id']}.json"
    graph.write_text(f"{n} {len(edges)}\n" + "".join(f"{u} {v}\n" for u, v in edges))
    process = subprocess.Popen(
        [str(QUEUE / "place" / ("place.exe" if n <= 256 else "place-big.exe")), str(graph), str(seconds),
         str(int.from_bytes(os.urandom(6), "little")), str(out), lengths, "0.6", "0.12"],
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    while True:
        try:
            code = process.wait(timeout=1)
            break
        except subprocess.TimeoutExpired:
            if (QUEUE / queue.STOP_FILE).exists():
                process.kill()
                process.wait()
                return None
    if code not in (0, 1):
        raise RuntimeError(f"place.exe ended with code {code}")
    return ev.read_json(out)


def examine(unit, layers, checker):
    """Check a reported split independently, then settle whether nine colours are enough."""
    source, home = QUEUE / unit["input"], SCAN / f"split-{unit['id']}-{int(time.time())}"
    report = rp.confirm(source, layers, proof_home(unit), home, checker)
    if report["verdict"] == "UNKNOWN":
        options = SimpleNamespace(seconds=3600.0, proof_seconds=3600.0, split_first=False)
        report = solver.check_one(source, home, options, checker)
        ev.write_json(home / "result.json", report)
    if report["verdict"] in queue.LOWER_BOUND:
        ev.write_json(QUEUE / "LOWER-BOUND-EVIDENCE.json",
                      {"found_utc": queue.stamp(), "entry": unit["id"], "attempt": str(home),
                       "report": report})
    return report["verdict"], str(home)


def main(base=60.0, limit=None):
    SCAN.mkdir(parents=True, exist_ok=True)
    log = (QUEUE / "side-run.log").open("a", encoding="utf-8", buffering=1)
    say = lambda text: log.write(f"{queue.stamp()}  {text}\n")  # noqa: E731
    results, receipt = SCAN / "results.jsonl", QUEUE / "scan-run.json"
    done = {json.loads(line)["id"] for line in results.read_text(encoding="utf-8").splitlines()} \
        if results.is_file() else set()
    state = {"pid": os.getpid(), "started_utc": queue.stamp(), "errors": 0, "stopped": False}
    try:
        checker = ev.find_checker(rp.REPO / "artifacts/tmp/earth-moon-offline/drat-trim.exe")
        if checker is None:
            raise ValueError("no DRAT checker")
        work = [u for u in units() if u["id"] not in done][:limit]
        state.update(graphs=len(work), finished=0)
        ev.write_json(receipt, state)
        say(f"placement scan started, {len(work)} graphs, {base:g} s each")
        for unit in work:
            if not settled(unit):
                row = {"id": unit["id"], "vertices": unit["vertices"], "edges": unit["edges"],
                       "spare": 6 * unit["vertices"] - 12 - unit["edges"],
                       "non9_verified": proof_home(unit) is not None,
                       "graphs": len(unit["core"]["members"]) if "core" in unit else 1}
                try:
                    found = burst(unit, base)
                    if found is None:
                        state["stopped"] = True
                        break
                    row.update(best=found["best_uncovered"], seconds=round(found["seconds"], 1),
                               moves=found["moves"], cycle_bests=found["cycle_bests"])
                    if row["best"] == 0:
                        say(f"{unit['id']} placement scan found a split; checking it")
                        row["verdict"], row["attempt"] = examine(unit, found["layers"], checker)
                        say(f"{unit['id']} split checked: {row['verdict']}")
                except Exception:
                    state["errors"] += 1
                    row["error"] = traceback.format_exc()
                    say(f"{unit['id']} placement scan failed\n{row['error']}")
                with results.open("a", encoding="utf-8", newline="\n") as out:
                    out.write(json.dumps(row) + "\n")
            state["finished"] += 1
            ev.write_json(receipt, state)
    except Exception:
        state["error"] = traceback.format_exc()
        say(state["error"])
    ev.write_json(receipt, dict(state, ended_utc=queue.stamp()))
    say(f"placement scan ended, {state.get('finished', 0)} of {state.get('graphs', 0)} graphs")


if __name__ == "__main__":
    main(*(float(a) for a in sys.argv[1:2]), *(int(a) for a in sys.argv[2:3]))
