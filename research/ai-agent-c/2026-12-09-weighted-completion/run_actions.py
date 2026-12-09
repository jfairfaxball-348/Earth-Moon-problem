#!/usr/bin/env python3
"""Bounded Actions adapter for the existing Agent C search.cpp; no new search algorithm."""
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import re
import subprocess
import time
import networkx as nx

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / "research/ai-agent-b/2026-12-08-put-the-unit-weight-on-one-real-seat/weighted-targets.json"
SOURCE_BLOB = "c70789d898ddf2f0e5a78d865da517ab774b2026"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def load(target):
    raw = SOURCE.read_bytes()
    actual = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    require(actual == SOURCE_BLOB, "Pinned target source has changed")
    data = next(a["exact_target"] for a in json.loads(raw) if len(a["exact_target"]["edges"]) == target)
    n = data["n"]
    edges = sorted(tuple(sorted(e)) for e in data["edges"])
    require(n == 27 and len(edges) == target == len(set(edges)), "Wrong target")
    require(all(0 <= u < v < n for u,v in edges), "Invalid edge")
    weights = data["weights"]
    require(sorted(weights) == [1]*26+[2], "Wrong weights")
    edge_set = set(edges)
    # Every overweight independent set contains an overweight subset of <=4 labels.
    for k in range(1, 5):
        for a in itertools.combinations(range(n), k):
            if sum(weights[v] for v in a) > 3:
                require(any(e in edge_set for e in itertools.combinations(a, 2)), "Weight proof failed")
    word = data["ten"]
    require(len(word) == n and set(word) <= set(range(10)), "Bad ten-word")
    require(all(word[u] != word[v] for u,v in edges), "Bad ten-word edge")
    return n, edges, weights, word

def initial(target, edges):
    rows = json.loads(re.search(r'```json\s*(.*?)\s*```', (HERE/"README.md").read_text(), re.S).group(1))
    row = next(r for r in rows if r["m"] == target)
    owners = list(map(int, row["assignment"]))
    word = list(map(int, row["word"]))
    require(len(word) == 27 and max(word) < 9, "Bad incumbent word")
    require(len(owners) == len(edges), "Wrong incumbent length")
    require(all(p == 2 or word[u] != word[v] for (u,v),p in zip(edges,owners)), "Bad incumbent word edge")
    return owners

def check(n, edges, owners):
    require(len(owners) == len(edges) and set(owners) <= {0,1,2}, "Invalid assignment")
    pages, rotations = [], []
    for p in (0,1):
        page = [list(e) for e,v in zip(edges,owners) if v == p]
        graph = nx.Graph()
        graph.add_nodes_from(range(n))
        graph.add_edges_from(page)
        ok, emb = nx.check_planarity(graph)
        require(ok, "Nonplanar page")
        emb.check_structure()
        pages.append(page)
        rotations.append([list(emb.neighbors_cw_order(v)) for v in range(n)])
    return pages, rotations

def write(path, obj):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2) + "\n")
    tmp.replace(path)

def record(out, target, n, edges, weights, word, owners, seed):
    pages, rotations = check(n,edges,owners)
    missing = [list(e) for e,p in zip(edges,owners) if p == 2]
    obj = dict(n=n, target_edges=edges, weights=weights, ten_word=word,
               owners=owners, pages=pages, rotations=rotations, missing=missing,
               target=target, seed=seed, source_blob=SOURCE_BLOB,
               status="CERTIFIED_EXACT_TEN" if not missing else "PARTIAL_GEOMETRY_ONLY")
    write(out/"incumbent.json", obj)
    if not missing:
        write(out/"WITNESS.json", obj)
    return obj

def candidate(path, edges):
    rows = [tuple(map(int, line.split())) for line in path.read_text().splitlines()]
    require(len(rows) == len(edges) and all(len(r)==3 for r in rows), "Truncated solver output")
    require([r[:2] for r in rows] == edges, "Solver changed target")
    return [r[2] for r in rows]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", type=int, choices=[146,147,148], required=True)
    ap.add_argument("--lane", type=int, choices=[0,1], default=0)
    ap.add_argument("--phase", type=int, default=0)
    ap.add_argument("--seconds", type=int, default=60)
    ap.add_argument("--steps", type=int, default=1000000)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--solver", type=Path, required=True)
    ap.add_argument("--smoke", action="store_true")
    a=ap.parse_args()
    require(1 <= a.seconds <= 3240 and 1 <= a.steps <= 10000000, "Budget out of range")
    out=a.out.resolve(); out.mkdir(parents=True,exist_ok=True)
    solver=a.solver.resolve()
    n, edges, weights, word=load(a.target)
    if (out/"incumbent.json").exists():
        saved=json.loads((out/"incumbent.json").read_text())
        require(saved["source_blob"]==SOURCE_BLOB and saved["target"]==a.target, "Wrong checkpoint")
        require([tuple(e) for e in saved["target_edges"]]==edges, "Checkpoint graph changed")
        owners=saved["owners"]
    else:
        owners=initial(a.target,edges)
    best=record(out,a.target,n,edges,weights,word,owners,None)
    # In smoke, exercise both rejection and the zero-gap certificate path.
    if a.smoke:
        try:
            check(n,edges,owners[:-1])
        except ValueError:
            pass
        else:
            raise RuntimeError("Invalid assignment accepted")
        # K5 in one page is nonplanar; a known planar K4 split is accepted.
        try:
            check(5,list(itertools.combinations(range(5),2)),[0]*10)
        except ValueError:
            pass
        else:
            raise RuntimeError("Nonplanar control accepted")
        check(4,list(itertools.combinations(range(4),2)),[0]*6)
    if not best["missing"]:
        print("CERTIFIED_EXACT_TEN",flush=True)
        return
    deadline=time.monotonic()+a.seconds
    j=0
    while time.monotonic()<deadline:
        remaining=deadline-time.monotonic()
        if remaining<1: break
        seed=100000000+a.target*100000+a.lane*10000+a.phase*1000+j
        inp=f"{n} {len(edges)}\n"+"".join(f"{u} {v} {p}\n" for (u,v),p in zip(edges,owners))
        f=out/f"best-{seed}.txt"
        f.unlink(missing_ok=True)
        log=out/"search.log"
        with log.open("a") as l:
            l.write(f"\nseed {seed} phase {a.phase} steps {a.steps}\n");l.flush()
            timed_out=False
            try:
                proc=subprocess.run([str(solver),str(seed),str(a.steps)],input=inp,
                                    text=True,cwd=out,stdout=l,stderr=subprocess.STDOUT,
                                    timeout=min(180,remaining))
                require(proc.returncode==0, f"Solver failed: {proc.returncode}")
            except subprocess.TimeoutExpired:
                timed_out=True
                l.write("CAP: chunk wall-clock limit; only validated saved output retained\n")
        if f.exists():
            try:
                proposed=candidate(f,edges)
                check(n,edges,proposed)
            except (ValueError, nx.NetworkXException) as e:
                print(f"Rejected checkpoint {seed}: {e}",flush=True)
                # A normal solver exit with invalid output is a real failure.
                if not timed_out: raise
            else:
                if proposed.count(2)<owners.count(2):
                    owners=proposed
                    best=record(out,a.target,n,edges,weights,word,owners,seed)
                    print(f"IMPROVED {a.target}: {len(best['missing'])} missing seed {seed}",flush=True)
        j+=1
        write(out/"receipt.json",dict(target=a.target,lane=a.lane,phase=a.phase,
                                     chunks=j,missing=len(best["missing"]),status=best["status"]))
        if not best["missing"] or a.smoke: break
    print(json.dumps(dict(target=a.target,lane=a.lane,phase=a.phase,chunks=j,
                          missing=len(best["missing"]),status=best["status"])),flush=True)

if __name__=="__main__":
    main()
