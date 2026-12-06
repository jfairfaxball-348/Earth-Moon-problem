"""Independently verify literal instances of the biplanar K9 linking lemma."""
import argparse,gzip,itertools as it,json
from pathlib import Path
def e(x,y):return min(x,y),max(x,y)
def clique(S):return set(it.combinations(sorted(S),2))

def check(G,r):
 F={tuple(z) for z in r['edges']};assert F<=G
 s=r['linking'];a=s['a'];Y=set(s['Y']);M=s['merged_cliques']
 C={int(c) for c in M};assert len(Y)==8 and a not in Y
 assert C=={y for y in Y if e(a,y) not in F} and C and clique(Y)<=F
 for c0,Z in M.items():
    c=int(c0);Z=set(Z);assert len(Z)==8 and not Z&(Y|{a})
    assert clique(Z)<=F and all(e(a,z) in F or e(c,z) in F for z in Z)
 return F

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('evidence',type=Path);a=p.parse_args()
 with gzip.open(a.evidence,'rt') as f:R=json.load(f)
 for r in R:
    q=r['graph'];G={tuple(e) for e in q['edges']}
    F=[check(G,z) for z in r['proofs']]
    U=sorted(set.union(*F));k=0
    while not any(all(set(Z)&Q for Q in F) for Z in it.combinations(U,k)):k+=1
    print(r['source'],q['n'],len(F),'literal linking witnesses; certified deletion floor',k)
