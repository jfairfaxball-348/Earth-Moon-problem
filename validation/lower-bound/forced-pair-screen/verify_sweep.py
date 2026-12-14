"""Replay every positive in a self-contained gzip/JSONL survey bundle."""
import argparse
import base64
from collections import Counter
import gzip
import json
from pathlib import Path
from forced_pairs import verify


def verify_bundle(paths):
    counts=Counter();seen=set()
    for p in paths:
        raw=p.read_bytes()
        if p.suffix=='.b64':
            raw=base64.b64decode(b''.join(raw.split()),validate=True)
        if raw.startswith(b'\x1f\x8b'):
            raw=gzip.decompress(raw)
        for l in raw.splitlines():
            if not l.strip():
                continue
            d=json.loads(l)
            if d.get("verdict")!="NOT-BIPLANAR":
                raise ValueError("nonpositive entry in proof bundle")
            target=d["graph_sha256"]
            if target in seen:
                raise ValueError("duplicate labelled input in proof bundle")
            seen.add(target)
            verify(d["input_n"],d["input_edges"],d)
            counts[d["certificate"]["rule"]]+=1
    return counts


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('bundle',type=Path,nargs='+')
    a=p.parse_args()
    c=verify_bundle(a.bundle)
    print(json.dumps({ 'verified_NOT_BIPLANAR':sum(c.values()), 'rules':c},sort_keys=True))
