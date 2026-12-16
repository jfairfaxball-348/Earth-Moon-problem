"""Run this queue in rounds, unattended, and record the run's lifetime.

Runs the private copy of the solver in engine/tools, so that other work switching
branches in this checkout cannot change or remove the code under a running search.
Restarts the runner after a crash (at most three times an hour). It does not restart
after a requested stop, after lower-bound evidence, or once the queue is finished.
Start detached with pythonw.exe so no console is needed; stop with
  .venv\\Scripts\\python.exe tools/earth_moon_queue.py stop artifacts/tmp/earth-moon-queue
"""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
import time

WORKERS = 8


def write_receipt(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


if __name__ == "__main__":
    queue = Path(__file__).resolve().parent
    repo = queue.parents[2]
    python = repo / ".venv" / "Scripts" / "python.exe"
    checker = repo / "artifacts" / "tmp" / "earth-moon-offline" / "drat-trim.exe"
    log = queue / "rounds-run.log"
    run = {"pid": os.getpid(), "started_utc": utc_now(), "mode": "rounds", "workers": WORKERS,
           "queue": str(queue)}
    write_receipt(queue / "local-run-started.json", run)
    crashes, code = [], None
    while True:
        with log.open("a", encoding="utf-8") as out:
            out.write(f"\n=== runner start {utc_now()}\n")
            out.flush()
            code = subprocess.run(
                [str(python), "-u", str(queue / "engine" / "tools" / "earth_moon_queue.py"), "run", str(queue),
                 "--rounds", "--settled-seconds", "0", "--workers", str(WORKERS), "--drat-trim", str(checker)],
                cwd=repo, stdout=out, stderr=subprocess.STDOUT, check=False,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).returncode
            out.write(f"=== runner exit {code} at {utc_now()}\n")
        finished = code == 0 or (queue / "STOP").exists() or (queue / "LOWER-BOUND-EVIDENCE.json").exists()
        if finished:
            break
        crashes = [t for t in crashes if time.time() - t < 3600] + [time.time()]
        if len(crashes) > 3:
            break
        time.sleep(60)
    write_receipt(queue / "local-run-ended.json", dict(run, ended_utc=utc_now(), exit_code=code,
                                                       crashes_last_hour=len(crashes)))
    sys.exit(code)
