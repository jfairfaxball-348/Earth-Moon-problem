#!/usr/bin/env python3
"""The computer part of README.md: search for reductions, and independent check.

    python3 run_k8.py                  30 drawings from all over the list (about a minute)
    python3 run_k8.py control          the facts must accept true placements from real graphs (15 seconds)
    python3 run_k8.py all FOLDER       all drawings (about 6.5 hours with 4 processors); start it again to go on after a break
    python3 run_k8.py report FOLDER    what has been done so far

Needs Linux, g++, networkx and CaDiCaL 1.7.4 or later (Debian, Ubuntu: libcadical-dev).

FOLDER gets drawings.txt, the two programs and a result file for every piece of 20 drawings.  With --keep also the reductions
(4.7 GB), so that they can be checked again with "check".  -p N: number of processes.
"""
import argparse
import collections
import concurrent.futures
import glob
import gzip
import hashlib
import os
import random
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = "e6e7b1f03147f9cdc097e5c05a4da0f9"      # MD5 of drawings.txt
COUNT = 27560
# time limit and options for each attempt; what one attempt leaves open goes to the next one
STAGES = [["-t", "600"], ["-t", "600", "-f"], ["-t", "3000", "-s", "2"], ["-t", "6000", "-s", "3"], ["-t", "6000", "-s", "4", "-f"]]
FAILED = False


def build(folder, names):
    for name in names:
        source, program = os.path.join(HERE, name + ".cpp"), os.path.join(folder, name)
        if not os.path.exists(program) or os.path.getmtime(program) < os.path.getmtime(source):
            subprocess.run(["g++", "-O2", "-std=c++17", source, "-o", program, "-lcadical"], check=True)


def prepare(folder):
    os.makedirs(os.path.join(folder, "pieces"), exist_ok=True)
    build(folder, ("search_k8", "check_k8"))
    path = os.path.join(folder, "drawings.txt")
    if not os.path.exists(path):
        print("listing the drawings (half a minute)", flush=True)
        with open(path + ".part", "w") as out:
            subprocess.run([sys.executable, os.path.join(HERE, "drawings.py")], stdout=out, check=True)
        os.rename(path + ".part", path)
    if hashlib.md5(open(path, "rb").read()).hexdigest() != LIST:
        sys.exit("drawings.txt is not the list that was used")


def piece(folder, name, ids, options, keep):
    """Search and check for some drawings.  The result file is written only when the piece is complete."""
    global FAILED
    result = os.path.join(folder, "pieces", name + ".txt")
    if os.path.exists(result) or FAILED:
        return
    store = f"tee >(gzip -1 > {name}.gz) |" if keep else ""
    command = f"../search_k8 ../drawings.txt {' '.join(options)} | {store} ../check_k8 ../drawings.txt"
    run = subprocess.run(["bash", "-c", command], input=" ".join(map(str, ids)), text=True, capture_output=True, cwd=os.path.join(folder, "pieces"))
    if "FAILED" in run.stdout or not re.search(r"^drawings refuted", run.stdout, re.M):
        if not FAILED:
            print(f"piece {name}: {run.stdout[-1500:]} {run.stderr[-500:]}", flush=True)
        FAILED = True
        return
    with open(result + ".part", "w") as out:
        out.write(run.stdout)
    os.rename(result + ".part", result)


def results(folder):
    """number -> line of the checker, for all drawings that are refuted; and what each stage has left open"""
    done, left = {}, collections.defaultdict(set)
    for path in glob.glob(os.path.join(glob.escape(folder), "pieces", "*.txt")):
        stage = int(os.path.basename(path).split("-")[0])
        for line in open(path):
            w = line.split()
            if len(w) > 1 and w[1] == "ok":
                done[int(w[0])] = w
            elif len(w) > 1 and w[1] == "left":
                left[stage].add(int(w[0]))
    return done, left


def report(folder):
    done, left = results(folder)
    n = [int(w[3]) for w in done.values()]
    print(f"drawings refuted: {len(done)} of {COUNT}")
    if done:
        print(f"reductions: {sum(n)}, at most {max(n)} for one drawing; steps of the refutations: {sum(int(w[9]) for w in done.values())}")
    print("with F15 and F16:", sorted(k for k, w in done.items() if w[-1] == "F16"))
    for stage in sorted(left):
        print(f"left open by attempt {stage + 1} ({' '.join(STAGES[stage])}): {len(left[stage])}")
    if set(done) == set(range(COUNT)):
        print("ALL DRAWINGS ARE REFUTED")
        return True
    return False


def run_all(folder, processes, keep):
    prepare(folder)
    order = list(range(COUNT))
    random.Random(1).shuffle(order)
    start = time.time()
    with concurrent.futures.ThreadPoolExecutor(processes) as pool:
        for stage, options in enumerate(STAGES):
            done, left = results(folder)
            if stage == 0:
                jobs = [(f"0-{k // 20}", order[k:k + 20]) for k in range(0, COUNT, 20)]
            else:
                jobs = [(f"{stage}-{i}", [i]) for i in sorted(left[stage - 1] - set(done))]
            if stage and not jobs:
                break
            print(f"attempt {stage + 1}: {len(jobs)} pieces", flush=True)
            for k, _ in enumerate(pool.map(lambda j: piece(folder, *j, options, keep), jobs), 1):
                if k % 50 == 0 and not FAILED:
                    print(f"  {k} pieces, {(time.time() - start) / 3600:.1f} hours", flush=True)
            if FAILED:
                sys.exit("stopped because of a failure")
    return report(folder)


def check(folder, processes):
    """checks the stored reductions of all finished pieces again"""
    prepare(folder)

    def one(path):
        old = open(path).read()
        run = subprocess.run("../check_k8 ../drawings.txt", shell=True, input=gzip.open(path[:-4] + ".gz").read(), capture_output=True, cwd=os.path.join(folder, "pieces")).stdout.decode()
        same = [[" ".join(line.split()[:4]) for line in text.split("\n")[:-2]] for text in (old, run)]
        return same[0] == same[1] and "FAILED" not in run

    paths = sorted(glob.glob(os.path.join(glob.escape(folder), "pieces", "*.txt")))
    with concurrent.futures.ThreadPoolExecutor(processes) as pool:
        bad = [p for p, ok in zip(paths, pool.map(one, paths)) if not ok]
    print(f"checked {len(paths)} pieces again, different: {bad}")
    return not bad


def control():
    with tempfile.TemporaryDirectory() as folder:
        build(folder, ["check_k8"])
        path = os.path.join(folder, "placements.txt")
        with open(path, "wb") as out:
            out.write(gzip.open(os.path.join(HERE, "placements.txt.gz")).read())
        return subprocess.run([os.path.join(folder, "check_k8"), "-t", path]).returncode == 0


def sample(processes):
    with tempfile.TemporaryDirectory() as folder:
        prepare(folder)
        start = time.time()
        jobs = [(f"0-{i}", [i], ["-t", "600"]) for i in range(400, COUNT, 950)] + [("1-26347", [26347], ["-t", "600", "-f"])]
        with concurrent.futures.ThreadPoolExecutor(processes) as pool:
            list(pool.map(lambda j: piece(folder, *j, False), jobs))
        done, _ = results(folder)
        for k in sorted(done):
            print(f"drawing {k}: {done[k][3]} reductions checked, contradiction checked in {done[k][9]} steps" + (", with F15 and F16" if done[k][-1] == "F16" else ""))
        print(f"{len(done)} of {len(jobs)} drawings refuted, {time.time() - start:.0f} s")
        return len(done) == len(jobs)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", nargs="?", default="sample", choices=["sample", "control", "all", "report", "check"])
    p.add_argument("folder", nargs="?")
    p.add_argument("-p", type=int, default=os.cpu_count())
    p.add_argument("--keep", action="store_true")
    a = p.parse_args()
    if a.what not in ("sample", "control") and not a.folder:
        p.error("which folder?")
    if a.what == "sample":
        ok = sample(a.p)
    elif a.what == "control":
        ok = control()
    elif a.what == "all":
        ok = run_all(os.path.abspath(a.folder), a.p, a.keep)
    elif a.what == "check":
        ok = check(os.path.abspath(a.folder), a.p)
    else:
        ok = report(os.path.abspath(a.folder))
    sys.exit(0 if ok else 1)
