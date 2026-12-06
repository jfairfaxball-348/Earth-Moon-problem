"""Reproduce the finite four-disk obstruction; only NetworkX is needed."""
import argparse,collections,itertools as it,json,math,sys
from pathlib import Path
import networkx as nx
from separator_outer_disk import run as outer
from separator_one_inner_disk import run as one
from separator_two_inner_disk import run as two
from separator_three_inner_disk import run as three
from separator_balanced_disk import within_split

ROOT=Path(__file__).resolve().parent
VPATH=ROOT.parent/'2026-12-05-open-trim-exchange-frontier'/'two-edge-trim.json'

def edge(u,v):return min(u,v),max(u,v)
def main():
 p=argparse.ArgumentParser();p.add_argument('--deck',type=Path);a=p.parse_args()
 h=json.loads(VPATH.read_text());n=h['n'];E={tuple(e) for e in h['edges']};assert n==32 and len(E)==177
 A=json.loads((ROOT/'audit.json').read_text());U=set(A['shore']);S=set(A['ports']);W=set(range(n))-U-S
 N={u:{v for v in range(n) if edge(u,v) in E} for u in range(n)}
 classes=collections.defaultdict(set)
 for v in N:classes[frozenset(N[v]|{v})].add(v)
 assert [K for K in classes.values() if len(K)==6]==[U]
 assert set.union(*(N[v] for v in U))-U==S
 # Unique six-clique twin bank => every graph automorphism preserves
 # the separator, the opposite shore, and the bridge-or-diagonal condition.
 C={e for e in E if set(e)<=S};assert len(C)==4 and all(sum(u in e for e in C)==2 for u in S)
 T=set(it.combinations(sorted(S),2))-C
 B={edge(u,w) for u in U for w in W};assert len(T)==2 and len(B)==132 and not (B|T)&E
 v=min(S);P=outer(n,E,S,U,v)
 assert not P['witnesses_local'] and P['polygon_triangulations']==A['zero_inner']['all']==429
 Q=collections.Counter(q['status'] for q in P['rejected_splits'])
 assert Q=={k:v for k,v in A['zero_inner'].items() if k!='all'}
 for fun,key in ((one,'one_inner'),(two,'two_inner'),(three,'three_inner')):
    R=fun(n,E,S,U,v);assert not R['local_splits'] and R['counts']==A[key],key
 Q=within_split(n,E,sorted(S),U);assert not Q['feasible'] and Q['counts']==A['balanced_disk']
 print('CHECKED 429/1287/4620/17676 residual shapes and 132 balanced port profiles: no local disk')
 if a.deck:
    D=json.loads(a.deck.read_text());assert D['n']==n and D['d']==3
    for mode,V in D['pairs'].items():
       cnt=len(V);s=0;t=0
       for x in V:
          P=tuple({tuple(e) for e in F} for F in x['fills'])
          assert list(map(len,P))==list(map(int,mode)) and not P[0]&P[1]&E
          if all(P0&(B|T) for P0 in P):
             s+=1;t+=x['weight']
       R=A['coverage'][mode]
       assert cnt==R['total'] and s==R.get('survives_disk_gate',0)
       assert t==R.get('labelled_survives_disk_gate',0)
       if mode=='03':assert t==0
       else:
          M=math.comb(n,2)
          assert t==len(B|T)*(math.comb(M,2)-math.comb(M-len(B|T),2))
       print(mode,cnt,'total orbits,',s,'pass the bridge-or-diagonal condition')
if __name__=='__main__':main()
