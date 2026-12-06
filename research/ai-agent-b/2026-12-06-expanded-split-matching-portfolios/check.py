"""Replay the finite expanded matching portfolios with arbitrary star supports."""
import argparse,gzip,json
from pathlib import Path
def read(p):return json.loads(gzip.decompress(p.read_bytes()))
def main():
    p=argparse.ArgumentParser();p.add_argument('receipt',type=Path);p.add_argument('atlas',type=Path);a=p.parse_args()
    Q=read(a.receipt);Z=read(a.atlas)
    n=Z['root']['n'];U={tuple(e) for i in (1,2) for e in Z['root'][f'edges_part{i}']}
    R={q['id']:q for q in Z['rows']};seen=set();count=0
    for q in Q:
        i=q['split'];assert i in R and i not in seen;seen.add(i)
        c=q['palette'];assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in U)
        C=[sum(1<<u for u,v in enumerate(c) if v==j) for j in range(9)]
        F=[{sum(1<<k for k,S in enumerate(C) if S&w) for w in Z['support_pages'][j]['support_masks']} for j in R[i]['pages']]
        assert all(x|y!=511 for x in F[0] for y in F[1])
        L={tuple(map(tuple,z)) for z in q['motifs']};assert len(L)==len(q['motifs'])
        for A,B in L:
            assert all(0<=u<n for w in (A,B) for u in w)
            W=[set(range(9))-{c[u] for u in B0} for B0 in (A,B)]
            assert all(W) and len(W[0]|W[1])>=2
        count+=len(L)
    print('verified',count,'split-specific adjacent motifs alongside arbitrary individually feasible stars on',len(seen),'splits')
if __name__=='__main__':main()
