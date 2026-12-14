#!/usr/bin/env python3
"""Build and run a resumable, offline queue of repository candidates."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import contextmanager
import copy
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys
import threading

if __package__:
    from . import earth_moon_certificate as evidence, earth_moon_cores as cores
    from . import earth_moon_solver as solver
else:
    import earth_moon_certificate as evidence
    import earth_moon_cores as cores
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


def inventory_module():
    if __package__:
        from . import earth_moon_inventory as inventory
    else:
        import earth_moon_inventory as inventory
    return inventory


def new_entry(directory, index, item):
    """Write one intake graph to `inputs/` and describe it for queue.json."""
    data = item["data"]
    labels = [origin["name"] for origin in item["origins"] if "name" in origin]
    name = labels[0] if labels else f"{data['num_vertices']}-{len(data['edges'])}"
    key = f"{index:04d}-{name}"
    path = directory / "inputs" / f"{key}.json"
    evidence.write_json(path, data)
    return {"id": key, "input": path.relative_to(directory).as_posix(),
            "input_sha256": evidence.digest(path), "labelled_sha256": item["id"],
            "vertices": data["num_vertices"], "edges": len(data["edges"]),
            "documented_open": item["documented_open"],
            "has_ten_colouring": "coloring" in data,
            "seed_edges": max(0, min(len(data["edges"]), item["score"])),
            "origins": item["origins"]}


def build(directory):
    coverage = inventory_module().coverage
    if directory.exists():
        raise ValueError("choose a new queue directory")
    items, audit = coverage()
    (directory / "inputs").mkdir(parents=True)
    entries = [new_entry(directory, index, item) for index, item in enumerate(items, 1)]
    audit["counts"]["queued"] = len(entries)
    evidence.write_json(directory / "inventory-audit.json", audit)
    evidence.write_json(directory / "queue-status.json",
                        {"counts": {"PENDING": len(entries)},
                         "entries": [dict(id=entry["id"], verdict="PENDING") for entry in entries]})
    evidence.write_json(directory / "queue.json", {"schema": 1, "snapshot": audit["snapshot"],
                                                   "entries": entries})
    print(json.dumps(audit["counts"], indent=2))


def refresh(directory):
    """Append graphs the intake now finds and the queue does not hold yet.

    Existing entries keep their ids, inputs and attempts. A graph that is already queued,
    under these labels or others, only adds its source to that entry's origins. An entry
    whose graph the repository has since closed is marked `settled`, and is not searched again.
    Finished subgraph ladders pass their refutation on to their target.
    """
    with runner_lock(directory):
        queue = read_queue(directory)
        inventory = inventory_module()
        items, audit = inventory.coverage()
        items += ladder_targets(directory, inventory)
        added = merge(directory, queue, items, audit, inventory)
        settle_ladders(directory, read_queue(directory)["entries"])
        return added


def merge(directory, queue, items, audit, inventory):
    entries = queue["entries"]
    by_label = {origin["labelled_sha256"]: entry for entry in entries for origin in entry["origins"]}
    by_label.update({entry["labelled_sha256"]: entry for entry in entries})
    buckets = defaultdict(list)
    for entry in entries:
        path = directory / entry["input"]
        if evidence.digest(path) != entry["input_sha256"]:
            raise ValueError(f"queue input changed: {path}")
        n, edges, _ = evidence.read_graph(path)
        graph, bucket = inventory.fingerprint(n, edges)
        buckets[bucket].append((entry, graph))
    number = max((int(entry["id"].split("-")[0]) for entry in entries), default=0)
    counts, added = Counter(), []
    for item in items:
        labels = [item["id"], *(origin["labelled_sha256"] for origin in item["origins"])]
        entry, graph, bucket = next((by_label[key] for key in labels if key in by_label), None), None, None
        if entry is not None:
            counts["matched_labels"] += 1
        else:
            graph, bucket = inventory.fingerprint(item["data"]["num_vertices"], item["data"]["edges"])
            entry = next((old for old, g in buckets[bucket] if cores.isomorphism(graph, g) is not None), None)
            counts["matched_isomorphic"] += entry is not None
        if entry is None:
            number += 1
            entry = new_entry(directory, number, item)
            added.append(entry)
            buckets[bucket].append((entry, graph))
        else:
            new = [origin for origin in item["origins"] if origin not in entry["origins"]]
            entry["origins"].extend(new)
            counts["origins_recorded"] += len(new)
        by_label.update(dict.fromkeys(labels, entry))
    settled = {}
    for row in audit["excluded"]:
        if row["reason"] != "archived literal exclusion":
            continue
        for key in [row["id"], *(origin["labelled_sha256"] for origin in row["origins"])]:
            entry = by_label.get(key)
            if entry is not None and "settled" not in entry:
                settled[entry["id"]] = row["source"]
                entry["settled"] = {"reason": row["reason"], "source": row["source"]}
    counts["settled"] = len(settled)
    counts["added"] = len(added)
    record = {"refreshed_utc": stamp(), "snapshot": audit["snapshot"], "counts": dict(counts),
              "added": [entry["id"] for entry in added], "settled": settled}
    evidence.write_json(directory / f"inventory-audit-{audit['snapshot'][:8]}.json", audit)
    entries.extend(added)
    # The queue file goes last: an interrupted refresh leaves only unlisted inputs behind.
    evidence.write_json(directory / "queue.json",
                        dict(queue, entries=entries, refreshes=[*queue.get("refreshes", []), record]))
    rows, verdicts = status(directory, entries)
    evidence.write_json(directory / "queue-status.json", {"counts": verdicts, "entries": rows})
    print(json.dumps(dict(record, queued=len(entries), verdicts=verdicts), indent=2))
    return added


def read_ladder(source):
    """A directory of nested subgraphs of one target: (name, n, edges, labels) from small to large.

    The largest graph is the target. A step uses the target's labels, or lists them in `labels`,
    one for each of its own vertices.
    """
    steps = []
    for path in sorted(source.glob("*.json")):
        data = evidence.read_json(path)
        if isinstance(data, dict) and isinstance(data.get("edges"), list):
            n, edges, _ = evidence.read_graph(path)
            steps.append((path.name, n, edges, data.get("labels", list(range(n)))))
    steps.sort(key=lambda step: (len(step[2]), step[1], step[0]))
    if not steps:
        raise ValueError(f"no graph files in {source}")
    _, n, edges, _ = steps[-1]
    for name, step_n, step_edges, labels in steps:
        try:
            evidence.check_embedding(n, edges, step_n, step_edges, labels)
        except ValueError as exc:
            raise ValueError(f"{name} is not a subgraph of the ladder's target: {exc}") from exc
    return steps


def ladder(directory, source, args):
    """Search a ladder from its smallest graph up, until one is refuted and its proof replays."""
    checker = evidence.find_checker(args.drat_trim)
    if checker is None:
        raise ValueError("set --drat-trim or install the local DRAT checker before running a ladder")
    steps = read_ladder(source)
    _, n, edges, _ = steps[-1]
    text = json.dumps([[step_n, step_edges, labels] for _, step_n, step_edges, labels in steps])
    key = f"ladder-{sha256(text.encode('ascii')).hexdigest()[:8]}-{n}-{len(edges)}"
    (directory / "ladders").mkdir(exist_ok=True)
    with runner_lock(directory / "ladders"):
        record_path = directory / "ladders" / f"{key}.json"
        if record_path.is_file() and evidence.read_json(record_path)["verdict"] == "NOT_BIPLANAR":
            print(f"{key} is already refuted")
            return
        record = {"id": key, "source": source.as_posix(), "num_vertices": n, "edges": edges,
                  "verdict": "UNKNOWN", "steps": []}
        options = copy.copy(args)
        options.split_first = True
        options.proof_seconds = max(args.proof_seconds, args.seconds)
        for index, (name, step_n, step_edges, labels) in enumerate(steps, 1):
            home = directory / "attempts" / f"{key}-s{index:02d}"
            old = attempts(directory, {"id": home.name})
            attempt = home / f"{len(old) + 1:03d}"
            attempt.mkdir(parents=True)
            if old and (old[-1] / solver.CUT_LOG).is_file():
                os.replace(old[-1] / solver.CUT_LOG, attempt / solver.CUT_LOG)
            graph = home / "input.json"
            evidence.write_json(graph, {"num_vertices": step_n, "edges": step_edges})
            report = solver.check_one(graph, attempt, options, checker)
            evidence.write_json(attempt / "result.json", report)
            refuted = report["verdict"] == "NOT_BIPLANAR"  # check_one has already replayed the proof
            record["steps"].append({"graph": name, "vertices": step_n, "edges": len(step_edges),
                                    "verdict": report["verdict"], "attempt": f"{home.name}/{attempt.name}",
                                    "search_seconds": report.get("search_seconds")})
            print(f"{stamp()}  {key} step {index} of {len(steps)}, {name}: {report['verdict']}", flush=True)
            if refuted:
                record.update(verdict="NOT_BIPLANAR", refuted_by=index, map=labels, finished_utc=stamp())
            evidence.write_json(record_path, record)
            if report["verdict"] in LOWER_BOUND:
                evidence.write_json(directory / "LOWER-BOUND-EVIDENCE.json", {
                    "found_utc": stamp(), "entry": home.name, "attempt": str(attempt), "report": report})
                print(f"Lower-bound evidence saved in {attempt}", flush=True)
            if refuted or report["verdict"] in LOWER_BOUND:
                break


def ladder_targets(directory, inventory):
    """Intake items for the targets of finished ladders, so that each has a queue entry."""
    items = []
    for path in sorted((directory / "ladders").glob("*.json")):
        record = evidence.read_json(path)
        n, edges = record["num_vertices"], evidence.normalize_edges(record["edges"], record["num_vertices"])
        key = inventory.graph_id(n, edges)
        items.append({"id": key, "data": {"num_vertices": n, "edges": edges}, "score": 0, "documented_open": False,
                      "origins": [{"path": record["source"], "record": record["id"], "labelled_sha256": key}]})
    return items


def settle_ladders(directory, entries):
    by_id = {entry["id"]: entry for entry in entries}
    origins = {origin["record"]: entry["id"] for entry in entries for origin in entry["origins"]}
    for path in sorted((directory / "ladders").glob("*.json")):
        record = evidence.read_json(path)
        if record["verdict"] == "NOT_BIPLANAR":
            step, number = record["steps"][-1]["attempt"].split("/")
            attempt = directory / "attempts" / step / number
            settle(directory, by_id, {"id": step, "members": {origins[record["id"]]: {"map": record["map"]}}},
                   attempt, evidence.read_json(attempt / "result.json"))


def read_queue(directory):
    queue = evidence.read_json(directory / "queue.json")
    if queue["schema"] != 1:
        raise ValueError("unsupported queue format")
    return queue


def attempts(directory, entry):
    home = directory / "attempts" / entry["id"]
    if not home.is_dir():
        return []
    return sorted((path for path in home.iterdir() if path.is_dir()), key=lambda path: int(path.name))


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


def share_file(source, target):
    """Give `target` the contents of a finished proof file without storing them twice.

    Proof files are only ever replaced whole, never edited, so a hard link is safe.
    """
    try:
        os.link(source, target)
    except OSError:  # the file system has no hard links
        shutil.copyfile(source, target)


def already_tried(directory, entry, budget):
    """Whether a completed attempt by the current engine already had this budget.

    A core inherits its members' searches: their saved cuts are carried over.
    """
    sources = [entry, *({"id": member} for member in entry.get("core", {}).get("members", ()))]
    for attempt in (a for source in sources for a in attempts(directory, source)):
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
    else:
        if "core" in entry:
            cores.Cores(directory).import_cuts(
                entry["core"], lambda member: attempts(directory, {"id": member}),
                attempt / solver.CUT_LOG)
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
                    share_file(past / name, attempt / name)
                break
    try:
        report = solver.check_one(source, attempt, options, checker, stop)
    except (OSError, ValueError, RuntimeError) as exc:
        report = {"verdict": "ERROR", "error": str(exc), "engine": solver.ENGINE,
                  "budget_seconds": budget}
    evidence.write_json(attempt / "result.json", report)
    return attempt, report


def settle(directory, by_id, core, attempt, report):
    """Pass a refuted core's verdict to each unresolved graph that contains it.

    Each graph gets its own attempt directory with the checked vertex map, so
    `earth_moon_solver.py verify` can replay it. Returns the settled entry ids.
    """
    if report["verdict"] != "NOT_BIPLANAR":
        raise ValueError("only a refuted core settles the graphs that contain it")
    core_n, core_edges, _ = evidence.read_graph(attempt / "graph.json")
    digest, settled = evidence.digest(attempt / "graph.json"), []
    for member, record in core["members"].items():
        entry = by_id[member]
        if (latest(directory, entry) or {}).get("verdict", "PENDING") not in RETRYABLE:
            continue
        source = directory / entry["input"]
        if evidence.digest(source) != entry["input_sha256"]:
            raise ValueError(f"queue input changed: {source}")
        n, edges, _ = evidence.read_graph(source)
        evidence.check_embedding(n, edges, core_n, core_edges, record["map"])
        home = directory / "attempts" / member / f"{len(attempts(directory, entry)) + 1:03d}"
        home.mkdir(parents=True)
        evidence.write_json(home / "graph.json", {"num_vertices": n, "edges": edges})
        link = {"attempt": f"../../{core['id']}/{attempt.name}", "graph_sha256": digest}
        evidence.write_json(home / "core.json", dict(link, map=record["map"]))
        evidence.write_json(home / "result.json", {
            "vertices": n, "edges": len(edges), "graph_sha256": evidence.digest(home / "graph.json"),
            "proofs": {}, "core": dict(link, verdict=report["verdict"]), "verdict": report["verdict"],
            "source": str(source.resolve()), "search": "CORE", "search_seconds": 0,
            "budget_seconds": report.get("budget_seconds"), "engine": solver.ENGINE})
        settled.append(member)
    return settled


def plan_round(directory, entries, by_id, store, budget):
    """The searches for this round: one per shared core, otherwise one per graph."""
    work, seen = [], set()
    for entry in entries:
        if (latest(directory, entry) or {}).get("verdict", "PENDING") not in RETRYABLE:
            continue
        core = store.shared(entry["id"])
        if core is None:
            unit = entry
        elif core["id"] in seen:
            continue
        else:
            seen.add(core["id"])
            unit = store.unit(core, by_id)
        if not already_tried(directory, unit, budget):
            work.append(unit)
    return sorted(work, key=lambda e: (not e["documented_open"], e["edges"], e["id"]))


def recover(directory, by_id, store):
    """Finish passing on core results that an interrupted run had already reached."""
    for core in store.cores:
        done = attempts(directory, core)
        if not done or core["rejected"]:
            continue
        for attempt in reversed(done):
            if (attempt / "result.json").is_file():
                report = evidence.read_json(attempt / "result.json")
                if report["verdict"] == "NOT_BIPLANAR":
                    settled = settle(directory, by_id, core, attempt, report)
                    if settled:
                        print(f"{stamp()}  {core['id']} settles {len(settled)} graphs", flush=True)
                elif report["verdict"] == "NINE_COLOURABLE":
                    store.reject(core)
                break


def run_batch(directory, entries, work, budget, args, checker, stop, store=None):
    """Run `work` with up to args.workers searches at once. Return a lower-bound hit."""
    rows, _ = status(directory, entries)
    known = {entry["id"]: entry for entry in entries}
    verdicts = {row["id"]: row["verdict"] for row in rows}
    covered = sum(sum(verdicts[m] in RETRYABLE for m in unit["core"]["members"]) if "core" in unit else 1
                  for unit in work)
    pending, running = list(work), {}
    label = "uncapped" if budget is None else f"{budget:g} s"
    note = "" if covered == len(work) else f" in {len(work)} searches"
    print(f"{stamp()}  round {label}: {covered} graphs{note}, {args.workers} workers", flush=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        try:
            found = _drive(directory, rows, known, pending, running, pool, budget, args, checker, stop, store)
        except BaseException:
            stop.set()  # running searches see this within a second and kill their workers
            raise
    return found


def _drive(directory, rows, known, pending, running, pool, budget, args, checker, stop, store):
    """Keep the pool full; record each result as it lands."""
    found, by_id = None, {row["id"]: row for row in rows}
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
            note = ""
            if "core" not in entry:
                by_id[entry["id"]]["verdict"] = report["verdict"]
            elif report["verdict"] == "NOT_BIPLANAR":
                settled = settle(directory, known, entry["core"], attempt, report)
                for member in settled:
                    by_id[member]["verdict"] = report["verdict"]
                note = f"  settles {len(settled)} graphs"
            elif report["verdict"] == "NINE_COLOURABLE":
                store.reject(entry["core"])
                note = "  core rejected; its graphs go back to being searched whole"
            counts = dict(Counter(row["verdict"] for row in rows))
            evidence.write_json(directory / "queue-status.json", {"counts": counts, "entries": rows})
            seconds = report.get("search_seconds", 0)
            print(f"{stamp()}  {entry['id']}  {report['verdict']}  "
                  f"({report.get('search', '-')}, {seconds:.0f} s){note}", flush=True)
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


def strip_cores(directory, entries, store, processes, seconds=cores.STRIP_SECONDS):
    """Strip and group every graph that has survived a search and is not yet grouped."""
    survivors = [e for e in entries if (latest(directory, e) or {}).get("verdict") == "UNKNOWN"]
    say = lambda text: print(f"{stamp()}  {text}", flush=True)  # noqa: E731
    added = store.prepare(survivors, processes, seconds, stopped=(directory / STOP_FILE).exists, say=say)
    if added:
        shared = [c for c in store.cores if store.shared(next(iter(c["members"])))]
        say(f"stripped {added} graphs; {len(shared)} cores stand in for "
            f"{sum(len(c['members']) for c in shared)} graphs")


def run(directory, entries, args):
    checker = evidence.find_checker(args.drat_trim)
    if checker is None:
        raise ValueError("set --drat-trim or install the local DRAT checker before running the queue")
    stop = threading.Event()
    with runner_lock(directory):
        (directory / STOP_FILE).unlink(missing_ok=True)
        # Documented open targets first, then the cheapest graphs.
        order = lambda e: (not e["documented_open"], e["edges"], e["id"])  # noqa: E731
        ordered = sorted((e for e in entries if "settled" not in e), key=order)
        closed = sorted((e for e in entries if "settled" in e), key=order)
        try:
            if not args.rounds:
                rows, _ = status(directory, entries)
                verdicts = {row["id"]: row["verdict"] for row in rows}
                work = [e for e in ordered if verdicts[e["id"]] == "PENDING"
                        or (args.retry_unknown and verdicts[e["id"]] in RETRYABLE | {"ERROR"})]
                run_batch(directory, entries, work[:args.limit], args.seconds, args, checker, stop)
            else:
                index, by_id, store = 0, {entry["id"]: entry for entry in entries}, cores.Cores(directory)
                recover(directory, by_id, store)
                while not stop.is_set():
                    budget = (args.budgets[index] if index < len(args.budgets)
                              else args.budgets[-1] * 2 ** (index - len(args.budgets) + 1))
                    def without_verdict(group):
                        return [e for e in group if (latest(directory, e) or {}).get(
                            "verdict", "PENDING") in RETRYABLE]

                    unresolved = without_verdict(ordered)
                    # A geometric proof has closed these. In the short rounds, after the open
                    # graphs, look for a refutation that the DRAT checker can replay as well.
                    proofless = without_verdict(closed) if budget <= args.settled_seconds else []
                    if not unresolved and not proofless:
                        print(f"{stamp()}  no unresolved graphs remain", flush=True)
                        break
                    strip_cores(directory, unresolved, store, args.workers)
                    if (directory / STOP_FILE).exists():
                        stop.set()
                        break
                    work = plan_round(directory, unresolved, by_id, store, budget)
                    if work and run_batch(directory, entries, work, budget, args, checker, stop, store):
                        break
                    work = plan_round(directory, proofless, by_id, store, budget)
                    if work and run_batch(directory, entries, work, budget, args, checker, stop, store):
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
    for name in ("build", "refresh", "strip", "run", "ladder", "status", "stop"):
        command = commands.add_parser(name)
        command.add_argument("directory", type=Path)
        if name == "strip":
            command.add_argument("--workers", type=positive_int, default=DEFAULT_WORKERS)
            command.add_argument("--seconds", type=solver.positive_seconds, default=cores.STRIP_SECONDS,
                                 help=f"time allowed per graph (default {cores.STRIP_SECONDS})")
        if name == "ladder":
            command.add_argument("source", type=Path, help="directory of nested subgraphs of one target")
            command.add_argument("--seconds", type=solver.positive_seconds, default=3600,
                                 help="search time for each subgraph (default 3600)")
            command.add_argument("--proof-seconds", type=solver.positive_seconds, default=3600)
            command.add_argument("--drat-trim", type=Path)
        if name == "run":
            command.add_argument("--rounds", action="store_true",
                                 help="revisit every unresolved graph with growing budgets until "
                                      "none remain, lower-bound evidence appears, or STOP")
            command.add_argument("--budgets", type=budget_list, default=[60, 300, 1800, 7200, 28800],
                                 help="comma-separated round budgets in seconds; later rounds double "
                                      "the last one (default 60,300,1800,7200,28800)")
            command.add_argument("--settled-seconds", type=float, default=0,
                                 help="in rounds up to this budget, also search graphs that a repository "
                                      "proof has closed, after the open ones (default 0: never)")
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
        elif args.command == "refresh":
            refresh(args.directory)
        elif args.command == "ladder":
            ladder(args.directory, args.source, args)
        elif args.command == "stop":
            (args.directory / STOP_FILE).write_text(stamp() + "\n", encoding="utf-8")
            print("Stop requested. The runner kills its searches within a few seconds; "
                  "saved cuts let the next run resume.")
        else:
            queue = read_queue(args.directory)
            if args.command == "run":
                if args.uncapped and args.rounds:
                    raise ValueError("choose --rounds or --uncapped, not both")
                if args.uncapped:
                    args.seconds = args.proof_seconds = None
                    args.retry_unknown = True
                run(args.directory, queue["entries"], args)
            elif args.command == "strip":
                strip_cores(args.directory, queue["entries"], cores.Cores(args.directory),
                            args.workers, args.seconds)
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
