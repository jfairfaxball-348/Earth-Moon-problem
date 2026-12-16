"""Two-hourly check-in for this queue: health, progress since the last check-in, and alerts.

Run from the repository root:  .venv\\Scripts\\python.exe artifacts/tmp/earth-moon-queue/checkin.py
Prints JSON. Keeps the previous snapshot in checkin-last.json to report changes.
"""

from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess

QUEUE = Path(__file__).resolve().parent
LAST = QUEUE / "checkin-last.json"


def read(path, default=None):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return default


def latest_results(entries):
    out = {}
    for entry in entries:
        home = QUEUE / "attempts" / entry["id"]
        result = None
        if home.is_dir():
            for attempt in sorted(home.iterdir(), key=lambda p: int(p.name), reverse=True):
                result = read(attempt / "result.json")
                if result:
                    break
        out[entry["id"]] = result or {"verdict": "PENDING"}
    return out


def runner_processes():
    command = ("Get-CimInstance Win32_Process -Filter \"name='python.exe' or name='pythonw.exe'\" | "
               "Where-Object { $_.CommandLine -match 'launch-rounds|earth_moon_queue.py' } | "
               "Measure-Object | Select-Object -ExpandProperty Count")
    try:
        done = subprocess.run(["powershell", "-NoProfile", "-Command", command],
                              capture_output=True, text=True, timeout=60,
                              creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        return int(done.stdout.strip() or 0)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return -1


def main():
    now = datetime.now(timezone.utc)
    entries = read(QUEUE / "queue.json")["entries"]
    results = latest_results(entries)
    counts = dict(Counter(r["verdict"] for r in results.values()))
    state = read(QUEUE / "runner-state.json", {})
    updated = state.get("updated_utc")
    age = None
    if updated:
        stamp = datetime.strptime(updated, "%Y-%m-%d %H:%M:%SZ").replace(tzinfo=timezone.utc)
        age = round((now - stamp).total_seconds())
    previous = read(LAST, {})
    before = previous.get("verdicts", {})
    changed = Counter()
    for key, result in results.items():
        old = before.get(key)
        if old is not None and old != result["verdict"]:
            changed[f"{old}->{result['verdict']}"] += 1
    waiting = [e for e in entries if "settled" not in e
               and results[e["id"]]["verdict"] in {"PENDING", "UNKNOWN", "ERROR", "STOPPED"}]
    refuted = [key for key, r in results.items() if r["verdict"] == "NOT_BIPLANAR"
               and before.get(key, "NOT_BIPLANAR") != "NOT_BIPLANAR"]
    log = QUEUE / "rounds-run.log"
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines() if log.is_file() else []
    rounds = [line.split("  ", 1)[1] for line in lines if "  round " in line]
    report = {
        "checked_utc": now.strftime("%Y-%m-%d %H:%M UTC"),
        "lower_bound_evidence": read(QUEUE / "LOWER-BOUND-EVIDENCE.json"),
        "stop_file": (QUEUE / "STOP").exists(),
        "runner_processes": runner_processes(),
        "runner_state_age_seconds": age,
        "run_ended": read(QUEUE / "local-run-ended.json"),
        "round": {"budget_seconds": state.get("round_budget_seconds"),
                  "waiting": state.get("waiting_in_round"), "running": state.get("running")},
        "rounds_started": rounds[-3:],
        "counts": counts,
        "closed_by_geometric_proof": sum("settled" in e for e in entries),
        "still_being_searched": len(waiting),
        "still_being_searched_verdicts": dict(Counter(results[e["id"]]["verdict"] for e in waiting)),
        "since_last_checkin": {"previous_check": previous.get("checked_utc"),
                               "changes": dict(changed), "newly_refuted": refuted[:30],
                               "new_entries": sum(e["id"] not in before for e in entries) if before else 0},
        "ladders": [{k: r.get(k) for k in ("id", "source", "verdict", "refuted_by")} for r in
                    map(read, sorted((QUEUE / "ladders").glob("ladder-*.json")))],
        "error_lines_in_log": [line for line in lines
                               if " ERROR " in line or "(ERROR," in line][-5:],
        "crash_restarts_in_log": sum(line.startswith("=== runner exit") and not line.startswith(
            "=== runner exit 0") for line in lines),
    }
    LAST.write_text(json.dumps({"checked_utc": report["checked_utc"],
                                "verdicts": {k: r["verdict"] for k, r in results.items()}}),
                    encoding="utf-8")
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
