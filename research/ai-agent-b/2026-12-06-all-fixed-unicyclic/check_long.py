"""Check that every changed old palette keeps the fixed longer-cycle closures."""
import argparse,gzip,importlib.util,itertools,json
from pathlib import Path

def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palettes','method'):p.add_argument(k)
    a=p.parse_args();spec=importlib.util.spec_from_file_location('occupancy',a.method)
    o=importlib.util.module_from_spec(spec);spec.loader.exec_module(o)
    Z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()));P=json.loads(Path(a.palettes).read_text())
    assert len(P)==17 and len({v['id'] for v in P})==17
    R=[frozenset(S) for S in itertools.combinations(range(9),7)]
    for q in P:
        i=q['id'];d=q['palette'];F=Z['rotations'][i]['faces'];assert len(d)==38 and set(d)==set(range(9))
        assert all(d[u]!=d[v] for j in (1,2) for u,v in Z['root'][f'edges_part{j}'])
        assert all(len({d[u] for u in f+g})<=7 for f,g in itertools.product(*F))
        for r in (5,7,9):
            assert not any(o.search(w,F,d,K) for w,K in itertools.product(o.representatives(r),R))
        print(i,'two-list and all C5/C7/C9 patterns verified',flush=True)
if __name__=='__main__':main()
