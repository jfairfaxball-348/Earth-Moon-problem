"""Merge labelled corpus shards, and select open geometry targets."""
from collections import Counter
import argparse
import json
from pathlib import Path
import re

CUT = re.compile(r'(?:^|/)(?:planarity_cuts|nonplanar_cuts|cuts|cut_pool|kuratowski_cuts|witness_cuts|per_layer_cuts)(?:/|$)|\.cuts\.json(?:l)?$', re.I)
STRONG={"open","control","proper_ten_word","exact_ten_claim"}
SIGNAL=STRONG|{"target_path","partial_seed"}
DECIDED={"reported_split","verified_full_split","reported_nonbiplanar"}


def candidates(sources, summary):
    # Avoid decoding full edge lists for already decided or unmarked rows.
    # Corpus output places id first and tags last; fall back to JSON for
    # streams produced by other loaders.
    rows={};closed=set();all_ids=set();parse_id=re.compile(r'^\{"id":"([0-9a-f]{64})"')
    for f in sources:
        with f.open()as h:
            for l in h:
                if not l.strip():
                    continue
                summary["examined_graph_rows"]+=1
                m=parse_id.match(l);t=l.rfind('"tags":')
                z=None
                if m and t>=0 and l.rstrip().endswith(']}'):
                    ident=m.group(1); S=set(json.loads(l[t+7:].rstrip()[:-1]))
                else:
                    z=json.loads(l);ident=z["id"];S=set(z.get("tags",[]))
                if ident in all_ids:summary["duplicate_labelled_graph"]+=1
                all_ids.add(ident)
                if S&DECIDED:
                    closed.add(ident)
                    rows.pop(ident,None)
                    continue
                if ident in closed:
                    continue
                if not S&SIGNAL:
                    continue
                if z is None:z=json.loads(l)
                old=rows.get(ident)
                if old is None:
                    rows[ident]=[z['n'],z['edges'],z['label'],z.get('origins',[]),S]
                else:
                    old[3].extend(z.get('origins',[]));old[4].update(S)
    summary["distinct_labelled_graphs"]=len(all_ids)
    summary["decided"]=len(closed)
    summary["no_target_signal"]=len(all_ids)-len(closed)-len(rows)
    order=sorted(rows,key=lambda i:(not bool(rows[i][4]&STRONG),rows[i][0],rows[i][2]))
    for ident in order:
        n,edges,label,O,S=rows.pop(ident)
        if O and all(CUT.search(d.get("path","")) or CUT.search(d.get("record","")) for d in O):
            summary["proof_cut_only"]+=1
            continue
        if O and all(d["path"].startswith("validation/S045/") and
                     ("/journals/" in d["path"] or "CANDIDATES" in d["path"])
                     for d in O):
            summary["independently_drawn_s045_archive"]+=1
            continue
        z=dict(id=ident,n=n,edges=edges,label=label,origins=O,tags=sorted(S))
        z["target_strength"]="explicit" if S&STRONG else "candidate_or_partial"
        summary["selected_"+z["target_strength"]]+=1
        yield z


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("audit",type=Path)
    p.add_argument("sources",nargs="+",type=Path)
    args=p.parse_args()
    C=Counter()
    for z in candidates(args.sources,C):
        print(json.dumps(z,separators=(",",":"),ensure_ascii=True))
    args.audit.write_text(json.dumps(dict(C),indent=2)+"\n")

if __name__=="__main__":main()
