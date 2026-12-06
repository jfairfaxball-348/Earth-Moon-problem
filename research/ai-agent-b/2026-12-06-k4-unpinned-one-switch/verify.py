"""Check all one-switch cases without fixing an inherited ten-colour palette."""
import argparse,itertools as I,json,gzip
from pathlib import Path
def edge(u,v):return min(u,v),max(u,v)
def clique(U):return set(I.combinations(sorted(U),2))
def linking(E,r):
 F=set(map(tuple,r['edges']));assert F<=E
 D=r['linking'];a=D['a'];Y=set(D['Y']);C={int(u) for u in D['merged_cliques']}
 assert len(Y)==8 and a not in Y and clique(Y)<=F and C=={y for y in Y if edge(a,y) not in F} and C
 for d,U in D['merged_cliques'].items():
    d=int(d);U=set(U)
    assert len(U)==8 and not U&(Y|{a}) and clique(U)<=F and all(edge(a,v) in F or edge(d,v) in F for v in U)
 return F
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);a=p.parse_args()
 with gzip.open(a.source,'rt') as f:Q=json.load(f)
 for q in Q:
    n=q['n'];E=set(map(tuple,q['edges']));D=set.intersection(*(linking(E,w) for w in q['proofs']))
    Z={tuple(w['removed']):w['palettes'] for w in q['palettes']};assert set(Z)==D
    F=clique(range(n))-E
    for e,P in Z.items():
       assert P
       for c in P:
          assert len(c)==n and all(type(v)==int and 0<=v<9 for v in c)
          assert all(c[u]!=c[v] for u,v in E-{e})
       assert all(any(c[u]!=c[v] for c in P) for u,v in F)
    print(n,len(D),'eligible deletions',len(D)*len(F),'legal old-edge/new-edge switches checked')
