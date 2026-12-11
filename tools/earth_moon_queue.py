#!/usr/bin/env python3
"""Build and run a resumable, offline queue of repository candidates."""

import argparse
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import contextmanager
import copy
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import sys
import threading

if __package__:
    from . import earth_moon_certificate as evidence, earth_moon_solver as solver
else:
    import earth_moon_certificate as evidence
    import earth_moon_solver as solver


@contextmanager
def runner_lock(directory):
    """An operating-system lock releases even if the runner is killed."""
    with (directory / "runner.lock").open("a+b") as handle:
        if not handle.tell():
            handle.write(b"\n")
            handle.flush()
        handle.seek(0)
        if os.name == "nt":
            import msvcrt

            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as exc:
                raise ValueError("this queue already has a runner") from exc
        else:
            import fcntl

            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise ValueError("this queue already has a runner") from exc
        yield


def build(directory):
    if __package__:
        from .earth_moon_inventory import coverage
    else:
        from earth_moon_inventory import coverage

    if directory.exists():
        raise ValueError("choose a new queue directory")
    items, audit = coverage()
    directory.mkdir(parents=True)
    inputs = directory / "inputs"
    inputs.mkdir()
    entries = []
    for index, item in enumerate(items, 1):
        data = item["data"]
        labels = [origin["name"] for origin in item["origins"] if "name" in origin]
        name = labels[0] if labels else f"{data['num_vertices']}-{len(data['edges'])}"
        key = f"{index:04d}-{name}"
        path = inputs / f"{key}.json"
        evidence.write_json(path, data)
        entries.append({"id": key, "input": path.relative_to(directory).as_posix(),
                        "input_sha256": evidence.digest(path), "labelled_sha256": item["id"],
                        "vertices": data["num_vertices"], "edges": len(data["edges"]),
                        "documented_open": item["documented_open"],
                        "has_ten_colouring": "coloring" in data,
                        "seed_edges": max(0, min(len(data["edges"]), item["score"])),
                        "origins": item["origins"]})
    audit["counts"]["queued"] = len(entries)
    evidence.write_json(directory / "inventory-audit.json", audit)
    evidence.write_json(directory / "queue-status.json",
                        {"counts": {"PENDING": len(entries)},
                         "entries": [dict(id=entry["id"], verdict="PENDING") for entry in entries]})
    evidence.write_json(directory / "queue.json", {"schema": 1, "snapshot": audit["snapshot"],
                                                   "entries": entries})
    print(json.dumps(audit["counts"], indent=2))


def attempts(directory, entry):
    home = directory / "attempts" / entry["id"]
    if not home.is_dir():
        return []
    return sorted(home.iterdir(), key=lambda path: int(path.name))


def latest(directory, entry):
    for attempt in reversed(attempts(directory, entry)):
        result = attempt / "result.json"
        if result.is_file():
            return evidence.read_json(result)
    return None


def status(directory, entries):
    rows = []
    for entry in entries:
        result = latest(directory, entry)
        rows.append(dict(id=entry["id"], verdict=result["verdict"] if result else "PENDING"))
    return rows, dict(Counter(row["verdict"] for row in rows))


LOWER_BOUND = {"EXACT_TEN_BIPLANAR", "BIPLANAR_AT_LEAST_TEN", "BIPLANAR_AT_LEAST_ELEVEN"}
RETRYABLE = {"PENDING", "UNKNOWN", "ERROR"}  # an ERROR is re-attempted once per round
STOP_FILE = "STOP"


def stamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")


def already_tried(directory, entry, budget):
    """Whether a completed attempt by the current engine already had this budget."""
    for attempt in attempts(directory, entry):
        receipt = attempt / "result.json"
        if not receipt.is_file():
            continue
        result = evidence.read_json(receipt)
        if result.get("engine") != solver.ENGINE or result.get("search") not in {"FINISHED", "TIMEOUT"}:
            continue
        previous = result.get("budget_seconds")
        if previous is None or (budget is not None and previous >= budget):
            return True
    return False


def attempt_entry(directory, entry, args, budget, checker, stop):
    """Make the next attempt directory, carry evidence forward and run one search."""
    source = directory / entry["input"]
    if evidence.digest(source) != entry["input_sha256"]:
        raise ValueError(f"queue input changed: {source}")
    old = attempts(directory, entry)
    attempt = directory / "attempts" / entry["id"] / f"{len(old) + 1:03d}"
    attempt.mkdir(parents=True)
    options = copy.copy(args)
    options.seconds = budget
    options.proof_seconds = None if budget is None else max(args.proof_seconds, budget)
    # Search state is not evidence; move it so it is not duplicated per attempt.
    for past in reversed(old):
        cuts = past / solver.CUT_LOG
        if cuts.is_file():
            os.replace(cuts, attempt / cuts.name)
            break
    options.split_first = args.uncapped or (entry["documented_open"] and entry["has_ten_colouring"])
    for past in reversed(old):
        layers = past / "layers.json"
        if layers.is_file():
            shutil.copyfile(layers, attempt / layers.name)
            options.split_first = False
            break
    for past in reversed(old):
        receipt = past / "result.json"
        if receipt.is_file():
            proof = evidence.read_json(receipt).get("proofs", {}).get("non9", {})
            if proof.get("status") == "VERIFIED":
                for name in ("non9.cnf", "non9.drat"):
                    shutil.copyfile(past / name, attempt / name)
                break
    try:
        report = solver.check_one(source, attempt, options, checker, stop)
    except (OSError, ValueError, RuntimeError) as exc:
        report = {"verdict": "ERROR", "error": str(exc), "engine": solver.ENGINE,
                  "budget_seconds": budget}
    evidence.write_json(attempt / "result.json", report)
    return attempt, report


def run_batch(directory, entries, work, budget, args, checker, stop):
    """Run `work` with up to args.workers searches at once. Return a lower-bound hit."""
    rows, _ = status(directory, entries)
    by_id = {row["id"]: row for row in rows}
    pending, running = list(work), {}
    label = "uncapped" if budget is None else f"{budget:g} s"
    print(f"{stamp()}  round {label}: {len(work)} graphs, {args.workers} workers", flush=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        try:
            found = _drive(directory, rows, by_id, pending, running, pool, budget, args, checker, stop)
        except BaseException:
            stop.set()  # running searches see this within a second and kill their workers
            raise
    return found


def _drive(directory, rows, by_id, pending, running, pool, budget, args, checker, stop):
    """Keep the pool full; record each result as it lands."""
    found = None
    while pending or running:
        if (directory / STOP_FILE).exists():
            stop.set()
        while pending and len(running) < args.workers and not stop.is_set():
            entry = pending.pop(0)
            future = pool.submit(attempt_entry, directory, entry, args, budget, checker, stop)
            running[future] = entry
        if not running:
            break
        done, _ = wait(running, timeout=2.0, return_when=FIRST_COMPLETED)
        for future in done:
            entry = running.pop(future)
            try:
                attempt, report = future.result()
            except (OSError, ValueError, RuntimeError) as exc:
                attempt, report = None, {"verdict": "ERROR", "error": str(exc)}
            by_id[entry["id"]]["verdict"] = report["verdict"]
            counts = dict(Counter(row["verdict"] for row in rows))
            evidence.write_json(directory / "queue-status.json", {"counts": counts, "entries": rows})
            seconds = report.get("search_seconds", 0)
            print(f"{stamp()}  {entry['id']}  {report['verdict']}  "
                  f"({report.get('search', '-')}, {seconds:.0f} s)", flush=True)
            if report["verdict"] in LOWER_BOUND and found is None:
                found = {"found_utc": stamp(), "entry": entry["id"],
                         "attempt": str(attempt), "report": report}
                evidence.write_json(directory / "LOWER-BOUND-EVIDENCE.json", found)
                print(f"Lower-bound evidence saved in {attempt}", flush=True)
                stop.set()
        evidence.write_json(directory / "runner-state.json", {
            "updated_utc": stamp(), "pid": os.getpid(), "engine": solver.ENGINE,
            "round_budget_seconds": budget, "workers": args.workers,
            "running": sorted(entry["id"] for entry in running.values()),
            "waiting_in_round": len(pending),
            "counts": dict(Counter(row["verdict"] for row in rows))})
    return found


def run(directory, entries, args):
    checker = evidence.find_checker(args.drat_trim)
    if checker is None:
        raise ValueError("set --drat-trim or install the local DRAT checker before running the queue")
    stop = threading.Event()
    with runner_lock(directory):
        (directory / STOP_FILE).unlink(missing_ok=True)
        # Documented open targets first, then the cheapest graphs.
        ordered = sorted(entries, key=lambda e: (not e["documented_open"], e["edges"], e["id"]))
        try:
            if not args.rounds:
                rows, _ = status(directory, entries)
                verdicts = {row["id"]: row["verdict"] for row in rows}
                work = [e for e in ordered if verdicts[e["id"]] == "PENDING"
                        or (args.retry_unknown and verdicts[e["id"]] in RETRYABLE | {"ERROR"})]
                run_batch(directory, entries, work[:args.limit], args.seconds, args, checker, stop)
            else:
                index = 0
                while not stop.is_set():
                    budget = (args.budgets[index] if index < len(args.budgets)
                              else args.budgets[-1] * 2 ** (index - len(args.budgets) + 1))
                    unresolved = [e for e in ordered if (latest(directory, e) or {}).get(
                        "verdict", "PENDING") in RETRYABLE]
                    if not unresolved:
                        print(f"{stamp()}  no unresolved graphs remain", flush=True)
                        break
                    work = [e for e in unresolved if not already_tried(directory, e, budget)]
                    if work and run_batch(directory, entries, work, budget, args, checker, stop):
                        break
                    index += 1
        except KeyboardInterrupt:
            stop.set()
            raise
        finally:
            state = directory / "runner-state.json"
            if state.is_file():
                last = evidence.read_json(state)
                evidence.write_json(state, dict(last, running=[], ended_utc=stamp(),
                                                stopped=stop.is_set()))
        _, counts = status(directory, entries)
        print(json.dumps(counts, indent=2))


def positive_int(value):
    count = int(value)
    if count <= 0:
        raise argparse.ArgumentTypeError("expected a positive number")
    return count


def budget_list(value):
    budgets = [solver.positive_seconds(part) for part in value.split(",") if part.strip()]
    if not budgets or budgets != sorted(budgets):
        raise argparse.ArgumentTypeError("expected increasing comma-separated seconds")
    return budgets


DEFAULT_WORKERS = max(1, min(10, (os.cpu_count() or 2) - 4))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("build", "run", "status", "stop"):
        command = commands.add_parser(name)
        command.add_argument("directory", type=Path)
        if name == "run":
            command.add_argument("--rounds", action="store_true",
                                 help="revisit every unresolved graph with growing budgets until "
                                      "none remain, lower-bound evidence appears, or STOP")
            command.add_argument("--budgets", type=budget_list, default=[60, 300, 1800, 7200, 28800],
                                 help="comma-separated round budgets in seconds; later rounds double "
                                      "the last one (default 60,300,1800,7200,28800)")
            command.add_argument("--workers", type=positive_int, default=DEFAULT_WORKERS,
                                 help=f"searches run at once (default {DEFAULT_WORKERS})")
            command.add_argument("--seconds", default=300, type=solver.positive_seconds)
            command.add_argument("--proof-seconds", default=120, type=solver.positive_seconds)
            command.add_argument("--uncapped", action="store_true",
                                 help="one pass over unresolved graphs with no search or proof deadline")
            command.add_argument("--drat-trim", type=Path)
            command.add_argument("--limit", type=positive_int)
            command.add_argument("--retry-unknown", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "build":
            build(args.directory)
        elif args.command == "stop":
            (args.directory / STOP_FILE).write_text(stamp() + "\n", encoding="utf-8")
            print("Stop requested. The runner kills its searches within a few seconds; "
                  "saved cuts let the next run resume.")
        else:
            queue = evidence.read_json(args.directory / "queue.json")
            if queue["schema"] != 1:
                raise ValueError("unsupported queue format")
            if args.command == "run":
                if args.uncapped and args.rounds:
                    raise ValueError("choose --rounds or --uncapped, not both")
                if args.uncapped:
                    args.seconds = args.proof_seconds = None
                    args.retry_unknown = True
                run(args.directory, queue["entries"], args)
            else:
                _, counts = status(args.directory, queue["entries"])
                print(json.dumps(counts, indent=2))
                state = args.directory / "runner-state.json"
                if state.is_file():
                    print(json.dumps(evidence.read_json(state), indent=2))
    except (ImportError, OSError, RuntimeError, ValueError) as exc:
        print(f"earth_moon_queue: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("\nQueue paused. Completed attempts and saved checkpoints are retained.", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
