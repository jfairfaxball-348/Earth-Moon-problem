#!/usr/bin/env python3
"""Build and run a resumable, offline queue of repository candidates."""

import argparse
from collections import Counter
from contextlib import contextmanager
import json
import os
from pathlib import Path
import shutil
import sys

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


def run(directory, entries, args):
    checker = evidence.find_checker(args.drat_trim)
    if checker is None:
        raise ValueError("set --drat-trim or install the local DRAT checker before running the queue")
    with runner_lock(directory):
        rows, _ = status(directory, entries)
        unresolved = {"UNKNOWN", "ERROR", "BIPLANAR_AT_LEAST_TEN", "BIPLANAR_AT_LEAST_ELEVEN"}
        work = [entry for row, entry in zip(rows, entries) if row["verdict"] == "PENDING"
                or (args.retry_unknown and row["verdict"] in unresolved)]
        by_id = {row["id"]: row for row in rows}
        for entry in work[:args.limit]:
            source = directory / entry["input"]
            if evidence.digest(source) != entry["input_sha256"]:
                raise ValueError(f"queue input changed: {source}")
            old = attempts(directory, entry)
            attempt = directory / "attempts" / entry["id"] / f"{len(old) + 1:03d}"
            attempt.mkdir(parents=True)
            for past in reversed(old):
                cuts = past / "partition-checkpoint.json"
                if cuts.is_file():
                    shutil.copyfile(cuts, attempt / cuts.name)
                    break
            args.split_first = args.uncapped or (entry["documented_open"] and entry["has_ten_colouring"])
            for past in reversed(old):
                layers = past / "layers.json"
                if layers.is_file():
                    shutil.copyfile(layers, attempt / layers.name)
                    args.split_first = False
                    break
            for past in reversed(old):
                receipt = past / "result.json"
                if receipt.is_file():
                    proof = evidence.read_json(receipt).get("proofs", {}).get("non9", {})
                    if proof.get("status") == "VERIFIED":
                        for name in ("non9.cnf", "non9.drat"):
                            shutil.copyfile(past / name, attempt / name)
                        break
            print(f"{entry['id']}  attempt {attempt.name}", flush=True)
            try:
                report = solver.check_one(source, attempt, args, checker)
            except (OSError, ValueError, RuntimeError) as exc:
                report = {"verdict": "ERROR", "error": str(exc)}
            evidence.write_json(attempt / "result.json", report)
            by_id[entry["id"]]["verdict"] = report["verdict"]
            counts = dict(Counter(row["verdict"] for row in rows))
            evidence.write_json(directory / "queue-status.json", {"counts": counts, "entries": rows})
            print(f"{entry['id']}  {report['verdict']}", flush=True)
            if report["verdict"] in {"EXACT_TEN_BIPLANAR", "BIPLANAR_AT_LEAST_ELEVEN"} or (
                    report["verdict"] == "BIPLANAR_AT_LEAST_TEN" and not args.uncapped):
                print(f"Lower-bound evidence saved in {attempt}", flush=True)
                break
            if args.uncapped and (report["verdict"] in unresolved
                                  or report.get("search") == "ERROR"):
                raise RuntimeError(f"uncapped run stopped for unresolved evidence in {attempt}")
        _, counts = status(directory, entries)
        print(json.dumps(counts, indent=2))


def positive_int(value):
    count = int(value)
    if count <= 0:
        raise argparse.ArgumentTypeError("expected a positive number")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("build", "run", "status"):
        command = commands.add_parser(name)
        command.add_argument("directory", type=Path)
        if name == "run":
            command.add_argument("--seconds", default=300, type=solver.positive_seconds)
            command.add_argument("--proof-seconds", default=120, type=solver.positive_seconds)
            command.add_argument("--uncapped", action="store_true",
                                 help="retry unresolved graphs with no search or proof deadline")
            command.add_argument("--drat-trim", type=Path)
            command.add_argument("--limit", type=positive_int)
            command.add_argument("--retry-unknown", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "build":
            build(args.directory)
        else:
            queue = evidence.read_json(args.directory / "queue.json")
            if queue["schema"] != 1:
                raise ValueError("unsupported queue format")
            if args.command == "run":
                if args.uncapped:
                    args.seconds = args.proof_seconds = None
                    args.retry_unknown = True
                run(args.directory, queue["entries"], args)
            else:
                _, counts = status(args.directory, queue["entries"])
                print(json.dumps(counts, indent=2))
    except (ImportError, OSError, RuntimeError, ValueError) as exc:
        print(f"earth_moon_queue: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("\nQueue paused. Completed attempts and saved checkpoints are retained.", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
