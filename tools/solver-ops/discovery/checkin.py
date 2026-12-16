"""Hourly check-in for the discovery campaigns (tools/earth_moon_discovery.py).

Run from the repository root:
    .venv\\Scripts\\python.exe artifacts/tmp/earth-moon-discovery/checkin.py          read-only report
    .venv\\Scripts\\python.exe artifacts/tmp/earth-moon-discovery/checkin.py --act    report, then resume or renew

Prints JSON. The live campaigns are listed in active.json beside this file; the previous
snapshot is kept in checkin-last.json so the report can say what changed.

--act does only two things, and nothing at all while any campaign records a breakthrough or an
uncertified UNSAT hit (those are for the owner first):
- resume a campaign whose supervisor died before its deadline without a STOP file
  (at most 3 resumes per campaign in 24 hours);
- renew a campaign that finished at its deadline: a new folder named for today's UTC date, the
  same settings, the next seed, a fresh 24-hour bound.
"""

import argparse
import ctypes
from datetime import datetime, timezone
import json
import os
import re
from pathlib import Path
import subprocess
import time

HERE = Path(__file__).resolve().parent
ACTIVE = HERE / "active.json"
LAST = HERE / "checkin-last.json"
HARDNESS = {0: "a stored colouring survives", 1: "tabu found a colouring", 2: "tabu failed, SAT found a colouring",
            3: "SAT timed out (UNKNOWN)", 4: "SAT said UNSAT"}


def read(path, default=None):
    for _ in range(5):
        try:
            return json.loads(Path(path).read_text(encoding="utf-8-sig"))
        except FileNotFoundError:
            return default
        except (OSError, ValueError):
            time.sleep(0.2)
    return default


def write(path, data):
    temporary = Path(str(path) + ".tmp")
    temporary.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8", newline="\n")
    os.replace(temporary, path)


def alive(pid):
    if not pid:
        return False
    if os.name != "nt":
        try:
            os.kill(int(pid), 0)
            return True
        except OSError:
            return False
    kernel = ctypes.windll.kernel32
    handle = kernel.OpenProcess(0x1000, False, int(pid))
    if not handle:
        return False
    code = ctypes.c_ulong()
    kernel.GetExitCodeProcess(handle, ctypes.byref(code))
    kernel.CloseHandle(handle)
    return code.value == 259


def utc(seconds):
    return time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(seconds))


def parse(stamp):
    return datetime.strptime(stamp, "%Y-%m-%d %H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()


def certificates(home):
    out = []
    for progress in sorted((home / "lineages").glob("*/progress.json")):
        data = read(progress, {})
        for c in data.get("certified", []):
            out.append({"lineage": data.get("lineage"), "status": c.get("status"), "n": c.get("n"),
                        "m": c.get("m"), "directory": c.get("directory")})
    return out


def examine(entry, last):
    home = Path(entry["home"])
    campaign = read(home / "campaign.json", {})
    report = read(home / "report.json", {})
    supervisor = read(home / "supervisor.json", {})
    now = time.time()
    deadline = parse(supervisor["deadline_utc"]) if supervisor.get("deadline_utc") else None
    running = alive(supervisor.get("pid"))
    breakthrough = (home / "BREAKTHROUGH.json").exists()
    uncertified = sorted(str(p) for p in home.glob("UNCERTIFIED-*.json"))
    stop = (home / "STOP").exists()
    if breakthrough:
        state = "BREAKTHROUGH"
    elif uncertified:
        state = "UNCERTIFIED_UNSAT"
    elif running:
        state = "RUNNING"
    elif stop:
        state = "STOPPED"
    elif report.get("final") and (deadline is None or now >= deadline - 120 or report.get("lineages_open") == 0):
        state = "FINISHED"
    else:
        state = "DIED"
    certs = certificates(home)
    seen = set(last.get("certificate_directories", []))
    rows = [r for r in report.get("rows", []) if "best_hardness" in r]
    rows.sort(key=lambda r: (r["best_hardness"], r["n"]), reverse=True)
    best = report.get("best_hardness", [0, 0])
    return {
        "name": entry["name"], "home": str(home), "state": state,
        "colours": campaign.get("colours"), "control": campaign.get("colours", 9) < 9,
        "bench_mode": campaign.get("bench"),
        "deadline": utc(deadline) if deadline else None,
        "hours_left": round(max(0.0, (deadline - now) / 3600), 1) if deadline else None,
        "workers": campaign.get("workers"), "workers_running": len(report.get("running", [])) if running else 0,
        "lineages": report.get("lineages"), "lineages_open": report.get("lineages_open"),
        "crashes": sum(r.get("crashes", 0) for r in report.get("rows", [])),
        "report_age_seconds": round(now - parse(report["updated_utc"])) if report.get("updated_utc") else None,
        "certificates": len([c for c in certs if c["status"] == "CERTIFIED"]),
        "new_certificates": [c for c in certs if c["directory"] not in seen],
        "exports": report.get("exports", 0), "new_exports": report.get("exports", 0) - last.get("exports", 0),
        "sat_calls": report.get("sat_calls", 0), "sat_unknown": report.get("sat_unknown", 0),
        "best_hardness": best, "best_hardness_means": HARDNESS.get(best[0]),
        "hardest_lineages": [{"id": r["id"], "strategy": r["strategy"], "source": r["source"], "n": r["n"],
                              "m": r["union_edges"], "hardness": [r["best_hardness"][0],
                                                                 round(r["best_hardness"][1], 4)]}
                             for r in rows[:3]],
        "orders_now": [min(report["orders_now"]), max(report["orders_now"])] if report.get("orders_now") else None,
        "proposals_per_second": report.get("proposals_per_second"),
        "breakthrough_file": str(home / "BREAKTHROUGH.json") if breakthrough else None,
        "uncertified_unsat_hits": uncertified,
        "_certificate_directories": sorted(c["directory"] for c in certs),
    }


def synthesis_row(entry, last):
    """Summary of one synthesis run (tools/earth_moon_synthesis.py): read-only, never restarted here."""
    home = Path(entry["home"])
    run = read(home / "run.json", {})
    progress = read(home / "progress.json", {})
    running = alive(run.get("pid")) and not progress.get("final")
    found = progress.get("found", [])
    seen = set(last.get("certificate_directories", []))
    breakthrough = (home / "BREAKTHROUGH.json").exists()
    uncertified = sorted(str(p) for p in home.glob("UNCERTIFIED-*.json"))
    return {
        "name": entry["name"], "home": str(home), "purpose": entry.get("purpose"),
        "state": "BREAKTHROUGH" if breakthrough else "UNCERTIFIED_UNSAT" if uncertified else
        "RUNNING" if running else progress.get("outcome", "NOT_STARTED"),
        "colours": progress.get("colours"), "fold": progress.get("fold"), "deadline": run.get("deadline_utc"),
        "seconds_used": progress.get("seconds_used"), "geometries": progress.get("geometries"),
        "geometries_exhausted": progress.get("exhausted"), "rounds": progress.get("rounds"),
        "colourings": progress.get("colourings"), "certified": progress.get("certified", 0),
        "new_certificates": [f for f in found if f["directory"] not in seen],
        "beyond_fractional": [f for f in found if f.get("beyond_fractional")],
        "breakthrough_file": str(home / "BREAKTHROUGH.json") if breakthrough else None,
        "uncertified_unsat_hits": uncertified,
        "_certificate_directories": sorted(f["directory"] for f in found),
    }


def engine(active, argv):
    return subprocess.run([active["python"], active["engine"], *argv], cwd=active["cwd"],
                          capture_output=True, text=True, timeout=600)


def act(active, entry, row, history):
    """Resume a dead supervisor, or renew a finished campaign. Returns a line saying what was done."""
    now = time.time()
    if row["state"] == "DIED":
        recent = [t for t in history.get(entry["home"], []) if now - t < 86400]
        if len(recent) >= 3:
            return f"{entry['name']}: died again after 3 resumes in 24 h; left for a look"
        supervisor = read(Path(entry["home"]) / "supervisor.json", {})
        left = (parse(supervisor["deadline_utc"]) - now) / 3600 if supervisor.get("deadline_utc") else entry["hours"]
        if left > 0.05:
            done = engine(active, ["resume", entry["home"], "--hours", f"{left:.2f}", "--detach"])
            history[entry["home"]] = recent + [now]
            return f"{entry['name']}: supervisor had died; resumed for {left:.1f} h (exit {done.returncode})"
        row["state"] = "FINISHED"
    if row["state"] == "FINISHED":
        old = Path(entry["home"])
        stem = re.sub(r"-\d{8}(-\d+)?$", "", old.name)
        day = time.strftime("%Y%m%d", time.gmtime(now))
        home = old.parent / f"{stem}-{day}"
        suffix = 2
        while home.exists():
            home = old.parent / f"{stem}-{day}-{suffix}"
            suffix += 1
        seed = entry["seed"] + 100
        argv = [a.replace("{home}", str(home)).replace("{seed}", str(seed)) for a in entry["argv"]]
        done = engine(active, argv)
        if done.returncode == 0:
            entry.setdefault("previous", []).append(entry["home"])
            entry["home"], entry["seed"] = str(home), seed
            return f"{entry['name']}: finished at its deadline; renewed as {home.name} for {entry['hours']} h"
        return f"{entry['name']}: renewal failed (exit {done.returncode}): {done.stderr.strip()[-300:]}"
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--act", action="store_true", help="resume dead campaigns and renew finished ones")
    parser.add_argument("--active", default=str(ACTIVE), help="registry of campaigns (for testing)")
    parser.add_argument("--last", default=str(LAST), help="previous snapshot (for testing)")
    args = parser.parse_args()
    active_path, last_path = Path(args.active), Path(args.last)
    active = read(active_path)
    last = read(last_path, {})
    rows = [examine(entry, last.get("campaigns", {}).get(entry["home"], {})) for entry in active["campaigns"]]
    synth = [synthesis_row(entry, last.get("synthesis", {}).get(str(Path(entry["home"])), {}))
             for entry in active.get("synthesis", [])]
    evidence = [r["breakthrough_file"] for r in rows + synth if r["breakthrough_file"]]
    uncertified = [h for r in rows + synth for h in r["uncertified_unsat_hits"]]
    actions = []
    history = last.get("resumes", {})
    if args.act:
        if evidence or uncertified:
            actions.append("no action taken: a breakthrough or uncertified UNSAT hit is recorded")
        else:
            for entry, row in zip(active["campaigns"], rows):
                line = act(active, entry, row, history)
                if line:
                    actions.append(line)
            write(active_path, active)
    out = {
        "checked_utc": utc(time.time()),
        "previous_check": last.get("checked_utc"),
        "lower_bound_evidence": evidence or None,
        "uncertified_unsat_hits": uncertified or None,
        "workers_allowed": active.get("workers_allowed"),
        "workers_running": sum(r["workers_running"] for r in rows),
        "needs_action": [f"{r['name']}: {r['state']}" for r in rows if r["state"] not in ("RUNNING",)],
        "actions": actions,
        "campaigns": [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows],
        "synthesis": [{k: v for k, v in r.items() if not k.startswith("_")} for r in synth],
    }
    print(json.dumps(out, indent=1))
    snapshot = {"checked_utc": out["checked_utc"], "resumes": history, "campaigns": {}}
    for entry, row in zip(active["campaigns"], rows):
        snapshot["campaigns"][row["home"]] = {"exports": row["exports"],
                                              "certificate_directories": row["_certificate_directories"]}
    snapshot["synthesis"] = {r["home"]: {"certificate_directories": r["_certificate_directories"]} for r in synth}
    write(last_path, snapshot)


if __name__ == "__main__":
    main()
