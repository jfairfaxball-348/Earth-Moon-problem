"""Turn broad intake into an auditable candidate stream, excluding raw proof cuts."""
from collections import Counter
import argparse
import json
from pathlib import Path
import re

CUT = re.compile(r'(?:^|/)(?:planarity_cuts|nonplanar_cuts|cuts|cut_pool|kuratowski_cuts|witness_cuts|per_layer_cuts)(?:/|$)|\.cuts\.json(?:l)?$', re.I)
STRONG={"open","control","proper_ten_word","exact_ten_claim"}
SIGNAL=STRONG|{"target_path","partial_seed"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("audit",type=Path)
    p.add_argument("sources",nargs="+",type=Path)
    args=p.parse_args()
    C=Counter();seen=set()
    for f in args.sources:
        with f.open()as h:
            for l in h:
                if not l.strip():
                    continue
                C["examined_graph_rows"]+=1
                z=json.loads(l);S=set(z.get("tags",[]))
                if S&{"reported_split","verified_full_split","reported_nonbiplanar"}:
                    C["decided"]+=1
                    continue
                if not S&SIGNAL:
                    C["no_target_signal"]+=1
                    continue
                O=z.get("origins",[])
                if O and all(CUT.search(d.get("path","")) or CUT.search(d.get("record","")) for d in O):
                    C["proof_cut_only"]+=1
                    continue
                if z["id"] in seen:
                    C["duplicate_labelled_graph"]+=1
                    continue
                seen.add(z["id"])
                z["target_strength"]="explicit" if S&STRONG else "candidate_or_partial"
                C["selected_"+z["target_strength"]]+=1
                print(json.dumps(z,separators=(",",":"),ensure_ascii=True))
    args.audit.write_text(json.dumps(dict(C),indent=2)+"\n")

if __name__=="__main__":main()
