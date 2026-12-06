"""Check old face-length hypotheses of the single-disk peeling bound."""
import argparse,collections,gzip,json
from pathlib import Path
def main():
    p=argparse.ArgumentParser();p.add_argument('certificate',type=Path);a=p.parse_args()
    z=json.loads(gzip.decompress(a.certificate.read_bytes()))
    X=collections.Counter()
    for r in z['rotations']:
        f=[max(len(L) for L in Q if len(L)==len(set(L)) and len(L)>=3) for Q in r['faces']]
        assert sum(f)<=11,(r['id'],f)
        X[sum(f)]+=1
    assert len(z['rotations'])==163
    print('certified simple-face length sums',dict(sorted(X.items())))
if __name__=='__main__':main()
