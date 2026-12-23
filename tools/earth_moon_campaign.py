#!/usr/bin/env python3
"""Run the moulding engine for hours or days: an archive of good map pairs, improved by many short jobs.

  seeds    collect the hand-built starting maps recorded in seed-fractional.json, cut to their cores
  build    compile tools/native/earth_moon_mould.cpp
  check    a self-test: find an easy nine-colour union and certify it with drat-trim
  run      start or resume a campaign folder; stops on its deadline, a STOP file or a breakthrough
  status   print the last report

Jobs (target K, base K - 1):
  wander   from a known hard K-chromatic union, flip a few borders and mould at K - 1 with the
           fractional wall on, to reach new ones
  climb    from an archived pair, sometimes with one more vertex, reduce the number of K-colourings left
  fresh    climb from a random pair (the control)
Results are search output. A union with no K-colouring is written to hits/ and certified at once
(planar layers, DRAT). At K = 9 that writes BREAKTHROUGH.json if certified, UNCERTIFIED.json if not,
and stops the run. Guide: tools/EARTH_MOON_CAMPAIGN.md.
"""
import argparse
from collections import Counter
from fractions import Fraction
import json
import os
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile
import time
import warnings

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import earth_moon_discovery as discovery  # noqa: E402
from tools.earth_moon_mould import edges_of, orient  # noqa: E402
from tools.fractional_chromatic import fractional_chromatic  # noqa: E402

NATIVE = ROOT / "tools/native"
EXE = NATIVE / ("earth_moon_mould.exe" if os.name == "nt" else "earth_moon_mould")
FRACTIONAL = ROOT / "validation/lower-bound/discovery/2026-12-16-hard-control-and-pause/seed-fractional.json"
SEEDS = ROOT / "tools/data/earth_moon_campaign_seeds.json"
MAX_N = 24            # exact counting is not practical above this
WANDER_KEEP = 300     # hard unions kept per order
CLIMB_KEEP = 25       # best pairs kept per (order, fractional band)


warnings.filterwarnings("ignore", message="The hashes produced")  # the version is pinned


def wl_hash(n, edges):
    import networkx as nx
    graph = nx.Graph(list(edges))
    graph.add_nodes_from(range(n))
    return nx.weisfeiler_lehman_graph_hash(graph, iterations=4)


def union(faces):
    return edges_of(faces[0]) | edges_of(faces[1])


# --------------------------------------------------------------------------- set-up

def build(_args=None):
    source = NATIVE / "earth_moon_mould.cpp"
    if os.name == "nt":
        subprocess.run(["cmd", "/c", str(NATIVE / "build_mould.bat")], check=True)
    else:
        subprocess.run(["g++", "-O3", "-march=native", "-std=c++17", "-o", str(EXE), str(source)], check=True)
    if not EXE.is_file():
        raise SystemExit("build produced no executable")
    print("built", EXE)


def cut(task):
    """One recorded seed cut to a vertex-minimal core with completed layers, or None if it is no use."""
    row, first, second, seconds = task
    n, first, second = row["n"], set(map(tuple, first)), set(map(tuple, second))
    if len(first | second) != row["m"]:
        raise ValueError(f"{row['id']}: source does not match its record")
    keep, unknown = set(range(n)), 0
    for v in sorted(range(n), key=lambda x: sum(x in e for e in first | second)):
        name = {x: i for i, x in enumerate(sorted(keep - {v}))}
        edges = sorted((name[a], name[b]) for a, b in first | second if a in name and b in name)
        status, _ = discovery.sat_colour(len(name), edges, 8, seconds)
        unknown += status not in ("SAT", "UNSAT")
        if status == "UNSAT":
            keep.discard(v)
    name = {x: i for i, x in enumerate(sorted(keep))}
    size = len(name)
    if size > MAX_N:
        return row["id"], size, None
    for attempt in range(200):  # filler edges can create an easy nine-colour subgraph: try other fillings
        rng, faces = random.Random(attempt), []
        for part in (first, second):
            inside = [tuple(sorted((name[a], name[b]))) for a, b in part if a in name and b in name]
            faces.append(orient(discovery.complete_layer(size, inside, rng)))
        frac = fractional_chromatic(size, sorted(union(faces)))
        if frac["exact"] and frac["lower"] <= 8:
            break
    else:
        return row["id"], size, None
    return row["id"], size, {"id": row["id"], "also": [], "source": row["source"], "original_n": n, "n": size,
                             "chi_f": str(frac["lower"]), "sat_unknowns": unknown, "faces": faces}


def seeds(args):
    """Hand-built unions with chi_f <= 8 needing nine colours, cut to vertex-minimal cores."""
    from multiprocessing import Pool

    rows = [r for r in json.loads(FRACTIONAL.read_text())["seeds"] if r["chi_f"] and Fraction(r["chi_f"]) <= 8]
    cache, tasks, out, seen, notes = {}, [], [], {}, Counter()
    for row in rows:
        path, _, index = row["source"].partition("#")
        if path not in cache:
            cache[path] = list(discovery.two_layer_records(json.loads((ROOT / path).read_text(encoding="utf-8-sig"))))
        n, first, second = cache[path][int(index or 0)]
        if n != row["n"]:
            raise ValueError(f"{row['id']}: source does not match its record")
        tasks.append((row, first, second, args.sat_seconds))
    with Pool() as workers:
        for name, size, seed in workers.imap(cut, tasks):
            notes[f"core {size}"] += 1
            key = seed and wl_hash(size, union(seed["faces"]))
            if key in seen:
                seen[key]["also"].append(name)
            elif seed is None:
                notes["not usable"] += 1
            else:
                seen[key] = seed
                out.append(seed)
            print(name, size, "used" if seed else "not usable", flush=True)
    SEEDS.parent.mkdir(exist_ok=True)
    head = {"tool": "tools/earth_moon_campaign.py seeds", "records": len(rows), "notes": dict(notes),
            "meaning": "oriented faces of two sphere triangulations; the union is not 8-colourable (SAT, unproved here)"}
    SEEDS.write_text(json.dumps(head)[:-1] + ', "seeds": [\n' + ",\n".join(json.dumps(r) for r in out) + "\n]}\n")
    print(len(out), "distinct starts;", dict(notes))


# --------------------------------------------------------------------------- one job

def write_start(path, n, faces):
    path.write_text("\n".join([str(n)] + [" ".join(map(str, f)) for layer in faces for f in layer]) + "\n")


def certify(folder, row, checker):
    first, second = map(edges_of, row["faces"])
    return discovery.certify(folder, row["n"], sorted(first), sorted(second - first), row["k"], checker, seconds=3600)


def self_check(args):
    text = subprocess.run([str(EXE), "run", "k=8", "n=14", "temp=0.3", "seconds=60"], check=True,
                          capture_output=True, text=True).stdout
    hit = next((r for r in map(json.loads, text.splitlines()) if r["kind"] == "hit"), None)
    if hit is None:
        raise SystemExit("self-test failed: no nine-colour union found")
    with tempfile.TemporaryDirectory() as folder:
        report = certify(Path(folder), hit, args.drat_trim)
    print("self-test:", report["status"], "in", hit["seconds"], "s")
    if report["status"] != "CERTIFIED":
        raise SystemExit(1)


# --------------------------------------------------------------------------- campaign

def band(x):
    """Fractional band of a pair: hard ones (chi_f <= 8) are kept apart from the easy kind."""
    return "8-" if x <= 8.0001 else "8-8.5" if x < 8.4999 else "8.5-9" if x < 8.9999 else "9+"


class Campaign:
    def __init__(self, home, args):
        self.home = Path(home).resolve()
        for name in ("jobs", "hits"):
            (self.home / name).mkdir(parents=True, exist_ok=True)
        path = self.home / "settings.json"
        if path.exists():
            self.settings = json.loads(path.read_text())
        else:
            self.settings = {"k": args.colours, "seeded": not args.no_seeds, "max_n": args.max_n, "min_n": args.min_n,
                             "job_seconds": args.job_seconds, "wall": args.colours == 8, "created": discovery.now()}
            discovery.atomic_json(path, self.settings)
        self.k = self.settings["k"]
        self.rng = random.Random()
        self.wander, self.climb, self.seen = {}, {}, set()   # n -> rows; (n, band) -> rows; hashes met
        self.totals, self.roots = Counter(), Counter()
        self.pool = self.home / "pool.jsonl"
        if self.pool.exists():
            for line in self.pool.read_text(encoding="utf-8").splitlines():
                try:
                    self.admit(json.loads(line))
                except ValueError:
                    pass  # a line cut short by a crash
        old = self.home / "report.json"
        if old.exists():
            data = json.loads(old.read_text())
            self.totals.update(data["totals"])
            self.roots.update(data["finds_by_seed"])
        if self.settings["seeded"]:
            for s in json.loads(SEEDS.read_text())["seeds"]:
                self.offer({"pool": "wander", "n": s["n"], "root": s["id"], "faces": s["faces"], "generation": 0})

    def admit(self, row):
        """Place a row in memory; False when it is a repeat or not good enough."""
        key = row["pool"] + row["hash"]
        if key in self.seen:
            return False
        if row["pool"] == "wander":
            rows = self.wander.setdefault(row["n"], [])
            rows.append(row)
            if len(rows) > WANDER_KEEP:  # drop a random non-seed of the best represented root
                crowd = Counter(r["root"] for r in rows if r["generation"])
                root = crowd.most_common(1)[0][0]
                rows.remove(self.rng.choice([r for r in rows if r["root"] == root and r["generation"]]))
        else:
            rows = self.climb.setdefault((row["n"], row["band"]), [])
            if len(rows) >= CLIMB_KEEP and row["count"] >= rows[-1]["count"]:
                return False
            rows.append(row)
            rows.sort(key=lambda r: r["count"])
            del rows[CLIMB_KEEP:]
        self.seen.add(key)
        return True

    def offer(self, row):
        row["hash"] = wl_hash(row["n"], union(row["faces"]))
        if not self.admit(row):
            return False
        with self.pool.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, separators=(",", ":")) + "\n")
        return True

    def pick(self):
        """Choose the next job: (kind, engine options, start row or None)."""
        rng, hard = self.rng, [r for rows in self.wander.values() for r in rows]
        lo, hi = self.settings["min_n"], self.settings["max_n"]
        roll = rng.random()
        if hard and roll < 0.35:
            root = rng.choice(sorted({r["root"] for r in hard}))
            row = rng.choice([r for r in hard if r["root"] == root])
            return "wander", {"k": self.k - 1, "wall": 1, "kicks": rng.randint(1, 5), "temp": rng.choice([0.08, 0.1, 0.15]),
                              "stall": 5000, "hits": 10, "chain": rng.randint(0, 1)}, row
        temp = rng.choice([0.02, 0.04, 0.07, 0.1, 0.15])
        if roll > 0.92 or not (hard or self.climb):
            return "fresh", {"k": self.k, "n": rng.randint(lo, min(hi, 21)), "temp": temp}, None
        cells = sorted(self.climb)
        if cells and (not hard or rng.random() < 0.6):
            rows = self.climb[rng.choice(cells)]
            row = rows[min(int(rng.expovariate(0.25)), len(rows) - 1)]
        elif hard:
            row = rng.choice(self.wander[rng.choice(sorted(self.wander))])
        else:
            row = rng.choice(self.climb[rng.choice(cells)])
        up = 1 if row["n"] < hi and rng.random() < 0.3 else 0
        return "climb", {"k": self.k, "kicks": rng.choice([0, 0, 1, 2, 4, 8, 16]), "grow": up, "temp": temp}, row

    def launch(self, number):
        kind, options, row = self.pick()
        options.setdefault("wall", int(self.settings["wall"]))
        options.update(seconds=self.settings["job_seconds"], seed=self.rng.getrandbits(62))
        base = self.home / "jobs" / f"{os.getpid()}-{number}"
        if row:
            write_start(base.with_suffix(".start"), row["n"], row["faces"])
            options["start"] = str(base.with_suffix(".start"))
        out = base.with_suffix(".out").open("w")
        flags = (discovery.BELOW_NORMAL | discovery.NO_WINDOW) if os.name == "nt" else 0
        process = subprocess.Popen([str(EXE), "run"] + [f"{a}={b}" for a, b in options.items()], stdout=out,
                                   stderr=subprocess.STDOUT, creationflags=flags)
        out.close()
        return {"process": process, "kind": kind, "row": row, "base": base, "options": options, "began": time.time()}

    def finish(self, job, checker):
        """Read a finished job's output into the archive. Returns True if the run must stop."""
        kind, row, stop = job["kind"], job["row"], False
        self.totals[f"{kind} jobs"] += 1
        path = job["base"].with_suffix(".out")
        text = path.read_text(errors="replace")
        ended = False
        for line in text.splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r["kind"] == "end":
                ended = True
                self.totals["recounts"] += r["evals"]
                self.totals["too heavy to count"] += r["heavy"]
                self.totals["easy hits refused"] += r["easy_refused"]
                continue
            root = row["root"] if row else "random"
            new = {"n": r["n"], "root": root, "faces": r["faces"], "generation": row["generation"] + 1 if row else 0}
            if r["kind"] == "hit" and r["k"] == self.k - 1:
                self.totals["wander finds"] += 1
                if self.offer(dict(new, pool="wander", chi_f=r["chi_f"])):
                    self.totals["wander finds, new"] += 1
                    self.roots[root] += 1
            elif r["kind"] == "best" and r["k"] == self.k:
                if self.offer(dict(new, pool="climb", band=band(r["chi_f"]), chi_f=r["chi_f"], count=r["count"])):
                    self.totals["climb improvements"] += 1
            elif r["kind"] == "hit":
                stop = self.target_hit(r, root, kind, checker) or stop
        if not ended:
            self.totals["failed jobs"] += 1
            with (self.home / "failures.log").open("a", encoding="utf-8") as f:
                f.write(f"{discovery.now()} {kind} code {job['process'].returncode} {job['options']} {text[-500:]}\n")
            if job["base"].with_suffix(".start").exists() and self.totals["failed jobs"] <= 20:
                shutil.copy(job["base"].with_suffix(".start"), self.home / f"failed-{job['base'].name}.start")
        for suffix in (".out", ".start"):
            try:
                job["base"].with_suffix(suffix).unlink(missing_ok=True)
            except OSError:
                pass  # Windows: a scanner may hold it; the next start clears it
        return stop

    def target_hit(self, r, root, kind, checker):
        """A union with no K-colouring according to the engine: save first, then certify."""
        self.totals["target hits"] += 1
        key = wl_hash(r["n"], union(r["faces"]))
        folder = self.home / "hits" / f"{r['n']}-{key[:12]}"
        if folder.exists():
            return False
        folder.mkdir()
        discovery.atomic_json(folder / "engine.json", dict(r, root=root, job=kind))
        try:
            report = certify(folder, r, checker)
        except Exception as error:  # the hit is already saved: report it rather than lose the run
            report = {"status": f"ERROR {type(error).__name__}: {error}"}
        discovery.atomic_json(folder / "summary.json", {"root": root, "job": kind, "chi_f": r["chi_f"], "report": report})
        self.totals["target hits, distinct"] += 1
        self.totals["target hits, certified"] += report["status"] == "CERTIFIED"
        print("HIT", folder.name, report["status"], "chi_f", r["chi_f"], "from", kind, root, flush=True)
        if self.k < 9:
            return False
        name = "BREAKTHROUGH.json" if report["status"] == "CERTIFIED" else "UNCERTIFIED.json"
        discovery.atomic_json(self.home / name, {"utc": discovery.now(), "folder": str(folder), "report": report})
        return True

    def report(self, running, deadline, session):
        best = {}
        for (n, b), rows in sorted(self.climb.items()):
            best.setdefault(str(n), {})[b] = rows[0]["count"]
        data = {"utc": discovery.now(), "pid": os.getpid(), "k": self.k, "running": len(running),
                "deadline_utc": time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime(deadline)), "session_hours": round(session / 3600, 2),
                "totals": dict(self.totals), "fewest_colourings_left": best,
                "hard_unions_held": {str(n): len(r) for n, r in sorted(self.wander.items())},
                "finds_by_seed": dict(self.roots),
                "breakthrough": (self.home / "BREAKTHROUGH.json").exists(), "uncertified": (self.home / "UNCERTIFIED.json").exists()}
        discovery.atomic_json(self.home / "report.json", data)
        return data

    def run(self, hours, workers, checker):
        began, deadline = time.time(), time.time() + 3600 * hours
        stops = [self.home / x for x in ("STOP", "BREAKTHROUGH.json", "UNCERTIFIED.json")]
        if any(p.exists() for p in stops):
            raise SystemExit("remove STOP, or deal with the recorded hit, before resuming")
        lock = self.home / "report.json"
        if lock.exists() and (old := json.loads(lock.read_text())).get("running") and old["pid"] != os.getpid() \
                and discovery.alive(old["pid"]) and time.time() - lock.stat().st_mtime < 300:
            raise SystemExit(f"already running as process {old['pid']}")
        for p in (self.home / "jobs").iterdir():
            try:
                p.unlink()  # leftovers of a killed run
            except OSError:
                pass        # Windows: an orphaned job still holds it for a minute or two
        limit = 3 * self.settings["job_seconds"] + 120
        running, number, stopping, reported, logged, streak = [], 0, False, 0.0, 0.0, 0
        while True:
            stopping = stopping or time.time() > deadline or any(p.exists() for p in stops)
            for job in list(running):
                if job["process"].poll() is None:
                    if time.time() - job["began"] > limit:  # a stuck job; on STOP the others finish normally
                        job["process"].kill()
                        job["process"].wait()
                    continue
                running.remove(job)
                failed = self.totals["failed jobs"]
                stopping = self.finish(job, checker) or stopping
                streak = streak + 1 if self.totals["failed jobs"] > failed and not stopping else 0
                if streak >= 20:
                    print("20 jobs failed in a row: stopping. See failures.log", flush=True)
                    stopping = True
            while not stopping and len(running) < workers:
                number += 1
                running.append(self.launch(number))
            if time.time() - reported > 20:
                data, reported = self.report(running, deadline, time.time() - began), time.time()
                if time.time() - logged > 3600:
                    logged = time.time()
                    with (self.home / "history.jsonl").open("a", encoding="utf-8") as f:
                        f.write(json.dumps({k: data[k] for k in ("utc", "totals", "fewest_colourings_left", "hard_unions_held")}) + "\n")
            if stopping and not running:
                break
            time.sleep(0.5)
        self.report(running, deadline, time.time() - began)


def run(args):
    if not EXE.is_file():
        build()
    home = Path(args.home).resolve()
    home.mkdir(parents=True, exist_ok=True)
    if args.detach:  # started outside this console, so it survives the app that launched it
        words = [sys.executable, "-u", str(Path(__file__).resolve())] + [a for a in sys.argv[1:] if a != "--detach"] + ["--log"]
        line = subprocess.list2cmdline(words)
        if os.name == "nt":  # hidden, because closing a visible console window would kill the run
            escaped = line.replace("'", "''")
            subprocess.run(["powershell", "-NoProfile", "-Command", "$ErrorActionPreference = 'Stop'; $hidden = New-CimInstance "
                            "-CimClass (Get-CimClass Win32_ProcessStartup) -ClientOnly -Property @{ShowWindow = 0}; "
                            "exit (Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments "
                            f"@{{CommandLine = '{escaped}'; CurrentDirectory = '{ROOT}'; ProcessStartupInformation = $hidden}}"
                            ").ReturnValue"], check=True)
        else:
            subprocess.Popen(words, cwd=str(ROOT), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, start_new_session=True)
        print("started; log:", home / "supervisor.log")
        return
    if args.log:
        sys.stdout = sys.stderr = (home / "supervisor.log").open("a", encoding="utf-8", buffering=1)
        print(discovery.now(), "started with", args.workers, "workers for", args.hours, "hours")
    Campaign(args.home, args).run(args.hours, args.workers, args.drat_trim)


def status(args):
    path = Path(args.home) / "report.json"
    data = json.loads(path.read_text())
    data["report_age_seconds"] = round(time.time() - path.stat().st_mtime)
    data["process_alive"] = discovery.alive(data["pid"])
    data["finds_by_seed"] = dict(Counter(data["finds_by_seed"]).most_common(12))
    print(json.dumps(data, indent=1))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(required=True)
    p = sub.add_parser("seeds"); p.add_argument("--sat-seconds", type=float, default=10); p.set_defaults(call=seeds)
    sub.add_parser("build").set_defaults(call=build)
    p = sub.add_parser("check"); p.add_argument("--drat-trim", required=True); p.set_defaults(call=self_check)
    p = sub.add_parser("status"); p.add_argument("home"); p.set_defaults(call=status)
    p = sub.add_parser("run"); p.add_argument("home"); p.add_argument("--drat-trim", required=True)
    p.add_argument("--hours", type=float, default=24); p.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 4))
    p.add_argument("--colours", type=int, default=9, choices=(8, 9), help="colours to defeat; 8 is the control")
    p.add_argument("--no-seeds", action="store_true", help="start from random maps only")
    p.add_argument("--min-n", type=int, default=19); p.add_argument("--max-n", type=int, default=MAX_N)
    p.add_argument("--job-seconds", type=int, default=120); p.add_argument("--detach", action="store_true")
    p.add_argument("--log", action="store_true", help=argparse.SUPPRESS); p.set_defaults(call=run)
    args = parser.parse_args()
    if getattr(args, "colours", 9) == 8 and not args.no_seeds:
        parser.error("the seeds already need nine colours: use --no-seeds with --colours 8")
    args.call(args)


if __name__ == "__main__":
    main()
