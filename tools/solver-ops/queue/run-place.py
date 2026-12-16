"""Try non-stop to place every edge of one core, alongside the main runner.

  pythonw run-place.py CORE SECONDS

Runs place/place.exe (flip annealing; it can find a split, never rule one out). State is in
place-run.json, progress and the best layout in place/CORE.json, log in side-run.log. A split
is rebuilt and checked here by the normal evidence code, with the core's verified non-9 proof,
before LOWER-BOUND-EVIDENCE.json is written. Creating STOP ends this search too.
"""

from pathlib import Path
import os
import shutil
import subprocess
import sys
import time
import traceback

QUEUE = Path(__file__).resolve().parent
REPO = QUEUE.parents[2]
sys.path.insert(0, str(QUEUE / "engine" / "tools"))
import networkx as nx  # noqa: E402
import earth_moon_certificate as ev  # noqa: E402
import earth_moon_queue as queue  # noqa: E402
import earth_moon_solver as solver  # noqa: E402

CYCLES = "3e8,3e9,3e10"  # moves per cooling: about 10 s, 90 s and 15 min


def confirm(source, best_layers, proofs, home, checker):
    """Rebuild the split from the graph itself and derive a verdict from evidence files."""
    home.mkdir(parents=True)
    solver.prepare_input(source, home)
    n, edges, _ = ev.read_graph(home / "graph.json")
    first = {tuple(e) for e in best_layers[0]}
    split = ([e for e in edges if e in first], [e for e in edges if e not in first])
    if not solver.try_layers(nx, home, n, split):
        raise ValueError("the reported split is not planar")
    if proofs is not None:
        for name in ("non9.cnf", "non9.drat", "coloring.json"):
            if (proofs / name).is_file():
                shutil.copyfile(proofs / name, home / name)
    report = ev.replay(home, checker, 3600)
    ev.write_json(home / "result.json", dict(report, source=str(source), search="PLACEMENT"))
    return report


def main(name, seconds):
    log = (QUEUE / "side-run.log").open("a", encoding="utf-8", buffering=1)
    say = lambda text: log.write(f"{queue.stamp()}  {text}\n")  # noqa: E731
    receipt, out = QUEUE / "place-run.json", QUEUE / "place" / f"{name}.json"
    state = {"core": name, "budget_seconds": seconds, "pid": os.getpid(), "started_utc": queue.stamp()}
    try:
        source = QUEUE / "cores" / f"{name}.json"
        n, edges, _ = ev.read_graph(source)
        checker = ev.find_checker(REPO / "artifacts/tmp/earth-moon-offline/drat-trim.exe")
        if checker is None:
            raise ValueError("no DRAT checker")
        graph = QUEUE / "place" / f"{name}.txt"
        graph.write_text(f"{n} {len(edges)}\n" + "".join(f"{u} {v}\n" for u, v in edges))
        if out.is_file():  # keep earlier runs' layouts and counts
            out.replace(out.with_name(f"{name}.{int(out.stat().st_mtime)}.json"))
        ev.write_json(receipt, state)
        say(f"{name} placement started, {seconds:g} s")
        process = subprocess.Popen(
            [str(QUEUE / "place" / "place.exe"), str(graph), str(seconds),
             str(int.from_bytes(os.urandom(6), "little")), str(out), CYCLES, "0.6", "0.12"],
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        while process.poll() is None:
            if (QUEUE / queue.STOP_FILE).exists():
                process.kill()
                process.wait()
                state["stopped"] = True
            time.sleep(1)
        found = ev.read_json(out) if out.is_file() else {}
        state.update(best_uncovered=found.get("best_uncovered"), cycles=found.get("cycles"),
                     exit_code=process.returncode)
        if found.get("best_uncovered") == 0:
            say(f"{name} placement found a split; checking it")
            proofs = next((a for a in reversed(queue.attempts(QUEUE, {"id": name}))
                           if (a / "result.json").is_file() and ev.read_json(a / "result.json").get(
                               "proofs", {}).get("non9", {}).get("status") == "VERIFIED"), None)
            home = QUEUE / "place" / f"split-{name}-{int(time.time())}"
            report = confirm(source, found["layers"], proofs, home, checker)
            state.update(verdict=report["verdict"], attempt=str(home))
            if report["verdict"] in queue.LOWER_BOUND:
                ev.write_json(QUEUE / "LOWER-BOUND-EVIDENCE.json",
                              {"found_utc": queue.stamp(), "entry": name, "attempt": str(home),
                               "report": report})
        say(f"{name} placement ended, fewest edges left {state['best_uncovered']}, "
            f"verdict {state.get('verdict', '-')}")
    except Exception:
        state["error"] = traceback.format_exc()
        say(state["error"])
    ev.write_json(receipt, dict(state, ended_utc=queue.stamp()))


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]))
