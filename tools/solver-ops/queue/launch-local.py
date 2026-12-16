"""Record the lifetime of this offline queue pass."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys


def write_receipt(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


if __name__ == "__main__":
    queue = Path(__file__).resolve().parent
    repo = queue.parents[2]
    run = {
        "pid": os.getpid(),
        "started_utc": utc_now(),
        "mode": "uncapped",
        "seconds_per_candidate": None,
        "seconds_per_proof": None,
        "queue": str(queue),
    }
    write_receipt(queue / "local-run-started.json", run)
    exit_code = 1
    try:
        exit_code = subprocess.run(
            [sys.executable, "-u", str(repo / "tools/earth_moon_queue.py"), "run",
             str(queue), "--uncapped"],
            cwd=repo,
            check=False,
        ).returncode
    finally:
        write_receipt(queue / "local-run-ended.json",
                      dict(run, ended_utc=utc_now(), exit_code=exit_code))
    sys.exit(exit_code)
