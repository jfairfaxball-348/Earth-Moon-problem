"""Run a fixed NDJSON corpus through the screen, writing replayable positives."""
import argparse
from collections import Counter, deque
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys
from forced_pairs import screen, verify


def jobs(source, settings):
    for i,line in enumerate(source,1):
        if line.strip():
            d=json.loads(line)
            yield i,d,settings


def test(job):
    i,d,settings=job
    try:
        r=screen(d["n"], d["edges"], **settings)
        if r["verdict"]=="NOT-BIPLANAR":
            verify(d["n"],d["edges"],r)
    except (ValueError, RecursionError, TimeoutError) as e:
        return i,d,dict(verdict="UNSCREENED",reason=str(e))
    return i,d,r


def batch(t):
    return [test(j) for j in t]


def bounded(pool, stream, workers):
    from itertools import islice
    backlog = deque()
    for _ in range(workers * 3):
        t = list(islice(stream, 12))
        if t:
            backlog.append(pool.submit(batch, t))
    while backlog:
        f = backlog.popleft()
        t = list(islice(stream, 12))
        if t:
            backlog.append(pool.submit(batch, t))
        yield from f.result()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs",type=Path)
    p.add_argument("results",type=Path)
    p.add_argument("--ledger",type=Path,required=True)
    p.add_argument("--jobs",type=int,default=6)
    p.add_argument("--flow-budget",type=int,default=16)
    p.add_argument("--support-budget",type=int,default=384)
    a=p.parse_args();C=Counter();O=Counter()
    a.results.parent.mkdir(parents=True,exist_ok=True)
    a.ledger.parent.mkdir(parents=True,exist_ok=True)
    with a.inputs.open() as source, a.results.open("w") as out, a.ledger.open("w") as ledger, ProcessPoolExecutor(max_workers=a.jobs) as pool:
        stream=jobs(source,dict(flow_budget=a.flow_budget,support_budget=a.support_budget))
        for i,d,r in bounded(pool,stream,a.jobs):
            s=r["verdict"];C[s]+=1
            r["input_row"]=i
            for k in ("id","label","tags","origins"):
                if k in d:r[k]=d[k]
            thin={k:v for k,v in r.items()if k!="certificate"}
            # The full provenance is recorded in input stream and positives.
            thin.pop("origins",None)
            ledger.write(json.dumps(thin,separators=(",",":"))+"\n")
            if s=="NOT-BIPLANAR":
                O[r["certificate"]["rule"]]+=1
                r["input_n"]=d["n"];r["input_edges"]=d["edges"]
                out.write(json.dumps(r,separators=(",",":"))+"\n")
            if i%25==0:
                print(i,dict(C),dict(O),file=sys.stderr,flush=True);out.flush();ledger.flush()
    print(json.dumps(dict(status=C,certificate_rules=O),sort_keys=True))

if __name__=="__main__":main()
