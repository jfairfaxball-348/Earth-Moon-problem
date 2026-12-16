"""Give one core its own longer search, alongside the main runner.

  pythonw run-side.py CORE SECONDS

Makes the core's next attempt exactly as the queue would: saved cuts and the non-9
proof are carried over, and the result lands in attempts/CORE, so the next round sees
it and skips any budget already spent. Creating STOP ends this search too.
Use it only for a core the current round has already finished with.
"""

from pathlib import Path
import os
import sys
import threading
import time
import traceback
from types import SimpleNamespace

QUEUE = Path(__file__).resolve().parent
REPO = QUEUE.parents[2]
sys.path.insert(0, str(QUEUE / "engine" / "tools"))
# Workers are started with sys.executable; use the console build, as the main runner does.
sys.executable = str(REPO / ".venv" / "Scripts" / "python.exe")
import earth_moon_certificate as ev  # noqa: E402
import earth_moon_cores as cores  # noqa: E402
import earth_moon_queue as queue  # noqa: E402


def main(name, seconds):
    log = (QUEUE / "side-run.log").open("a", encoding="utf-8", buffering=1)
    say = lambda text: log.write(f"{queue.stamp()}  {text}\n")  # noqa: E731
    receipt = QUEUE / "side-run.json"
    state = {"core": name, "budget_seconds": seconds, "pid": os.getpid(), "started_utc": queue.stamp()}
    try:
        by_id = {e["id"]: e for e in ev.read_json(QUEUE / "queue.json")["entries"]}
        store = cores.Cores(QUEUE)
        core = next(c for c in store.cores if c["id"] == name)
        unit = store.unit(core, by_id)
        busy = ev.read_json(QUEUE / "runner-state.json").get("running", [])
        if name in busy or queue.already_tried(QUEUE, unit, seconds):
            say(f"refused: {name} is being searched now or already had {seconds:g} s")
            return  # leave the receipt of any side run in progress alone
        checker = ev.find_checker(REPO / "artifacts/tmp/earth-moon-offline/drat-trim.exe")
        if checker is None:
            raise ValueError("no DRAT checker")
        stop = threading.Event()

        def watch():
            while not stop.is_set():
                if (QUEUE / queue.STOP_FILE).exists():
                    stop.set()
                time.sleep(1)

        threading.Thread(target=watch, daemon=True).start()
        ev.write_json(receipt, state)
        say(f"{name} started, {seconds:g} s")
        args = SimpleNamespace(proof_seconds=120, uncapped=False)
        attempt, report = queue.attempt_entry(QUEUE, unit, args, seconds, checker, stop)
        state.update(attempt=str(attempt), verdict=report["verdict"], search=report.get("search"),
                     search_seconds=report.get("search_seconds"), error=report.get("error"))
        if report["verdict"] == "NOT_BIPLANAR":
            state["settles"] = queue.settle(QUEUE, by_id, core, attempt, report)
        elif report["verdict"] in queue.LOWER_BOUND:
            ev.write_json(QUEUE / "LOWER-BOUND-EVIDENCE.json",
                          {"found_utc": queue.stamp(), "entry": name, "attempt": str(attempt),
                           "report": report})
        say(f"{name}  {report['verdict']}  ({report.get('search', '-')}, "
            f"{report.get('search_seconds', 0):.0f} s)  settles {state.get('settles', [])}")
    except Exception:
        state["error"] = traceback.format_exc()
        say(state["error"])
    ev.write_json(receipt, dict(state, ended_utc=queue.stamp()))


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]))
