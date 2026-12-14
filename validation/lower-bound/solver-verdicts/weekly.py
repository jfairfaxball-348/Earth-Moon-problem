"""Summarise the last days of a solver queue: new targets, verdicts, and what closed each graph.

    python weekly.py QUEUE [--days 7]
"""

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("queue", type=Path)
    parser.add_argument("--days", type=float, default=7)
    args = parser.parse_args()
    since = datetime.now(timezone.utc) - timedelta(days=args.days)
    queue = read(args.queue / "queue.json")
    refreshes = [r for r in queue.get("refreshes", []) if
                 datetime.strptime(r["refreshed_utc"], "%Y-%m-%d %H:%M:%SZ").replace(tzinfo=timezone.utc) >= since]
    added = {key for r in refreshes for key in r["added"]}
    screens, closed_new = Counter(), 0
    for refresh in refreshes:
        for key, source in refresh.get("settled", {}).items():
            checker = re.sub(r"^validation/lower-bound/", "", source).split(" ")[0]
            screen = re.search(r"\[(.+)\]$", source)
            screens[f"{checker}{' ' + screen[0] if screen else ''}"] += 1
            closed_new += key in added
    verdicts, new_verdicts, seconds = Counter(), Counter(), 0
    for entry in queue["entries"]:
        home = args.queue / "attempts" / entry["id"]
        tries = sorted((p for p in home.glob("*/result.json")), key=lambda p: int(p.parent.name))
        recent = [p for p in tries if p.stat().st_mtime >= since.timestamp()]
        if not recent:
            continue
        reports = [read(p) for p in recent]
        seconds += sum(r.get("search_seconds") or 0 for r in reports)
        result = reports[-1]["verdict"]
        if result == "NOT_BIPLANAR":
            result += " through a shared core or ladder" if reports[-1].get("search") == "CORE" else " by its own search"
        verdicts[result] += 1
        new_verdicts[result] += entry["id"] in added
    print(f"Since {since:%Y-%m-%d %H:%M} UTC: {len(refreshes)} refreshes, {len(added)} new targets")
    print(f"Closed by geometric screens: {sum(screens.values())}, of which new targets {closed_new}")
    for name, count in screens.most_common():
        print(f"  {count:5d}  {name}")
    print(f"Solver results ({seconds / 3600:.0f} hours of search on queued graphs):")
    for name, count in verdicts.most_common():
        print(f"  {count:5d}  {name}, of which new targets {new_verdicts[name]}")


if __name__ == "__main__":
    main()
