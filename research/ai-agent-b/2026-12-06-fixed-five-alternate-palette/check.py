"""Verify one two-list palette for both residual fixed C5 drawings."""
import argparse,gzip,importlib.util,itertools,json
from pathlib import Path

def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','method'):p.add_argument(k)
    a=p.parse_args()
    spec=importlib.util.spec_from_file_location('occupancy',a.method)
    o=importlib.util.module_from_spec(spec);spec.loader.exec_module(o)
    z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()))
    Q=json.loads(Path(a.palette).read_text());assert [d['id'] for d in Q]==[125,130] and Q[0]['palette']==Q[1]['palette']
    G=list(map(frozenset,itertools.combinations(range(9),7)))
    for d in Q:
        i=d['id'];F=z['rotations'][i]['faces'];c=d['palette']
        assert len(c)==38 and set(c)==set(range(9))
        assert all(c[u]!=c[v] for j in (1,2) for u,v in z['root'][f'edges_part{j}'])
        assert all(len({c[u] for u in a+b})<=7 for a,b in itertools.product(*F))
        for r in (5,7,9):
            W=o.representatives(r)
            assert not any(o.search(w,F,c,g) for w,g in itertools.product(W,G))
            print(i,r,len(W),'checked')
if __name__=='__main__':main()
