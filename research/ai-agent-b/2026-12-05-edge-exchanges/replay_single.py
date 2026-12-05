"""Replay a complete single-edge exchange exclusion with proper colourings."""
import argparse,gzip,itertools,json
from pathlib import Path
def main():
 p=argparse.ArgumentParser();p.add_argument('evidence');a=p.parse_args()
 h=json.loads(gzip.decompress(Path(a.evidence).read_bytes()));total=number=0
 for G in h:
    N=G['n'];E={tuple(e) for e in G['edges']};W=set(itertools.combinations(range(N),2));R=W-E
    assert len(E)==len(G['edges']) and E<=W
    seen=set()
    for z in G['cover']:
        e=tuple(z['remove']);assert e in E-seen;seen.add(e)
        U=set(R)
        for C in z['colourings']:
            assert len(C)==N and all(0<=c<9 for c in C)
            assert all(C[u]!=C[v] for u,v in E-{e})
            U={f for f in U if C[f[0]]==C[f[1]]};number+=1
        assert not U
    assert seen==E
    total+=len(E)*len(R)
    print(f'{G["lead"]}: all {len(E)*len(R):,} labelled exchanges are nine-colourable')
 print(f'VERIFIED: {total:,} exchanges covered by {number:,} proper colourings')
if __name__=='__main__':main()
