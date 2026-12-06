"""Exact middle restricted rotations for the unshadowed three-clique chain."""
import argparse,itertools as it,json
from functools import lru_cache
from pathlib import Path
import networkx as nx

def edge(x,y):return tuple(sorted((x,y)))
p,q,g,h,z=0,2,1,3,9
W=tuple(range(4,10))
E=set(it.combinations(range(10),2))-{edge(p,g),edge(q,h)}
REQ2={edge(p,q),edge(z,g),edge(z,h)}
parts=[(p,u,q,v) for u,v in zip(W,W[1:]+W[:1])]
G0={edge(a,b) for u in W for a,b in ((p,u),(q,u))}
def plane(V,X):
 A=nx.Graph();A.add_nodes_from(V);A.add_edges_from(X)
 return nx.check_planarity(A)[0]
@lru_cache(None)
def local(j,inner):
    L=parts[j];B={edge(u,v) for u,v in zip(L,L[1:]+L[:1])}
    V=sorted(set(L)|set(inner))
    X={e for e in it.combinations(V,2) if e in E and e not in (B|REQ2)}
    needed={edge(q,g) for v in inner if v==g}|{edge(p,h) for v in inner if v==h}
    if not needed<=X:return []
    R=[]
    for F in it.combinations(sorted(X-needed),1+3*len(inner)-len(needed)):
       Z=set(F)|needed;T=B|Z|{edge(10,u) for u in L}
       if plane(V+[10],T):R.append(Z)
    return R

def main():
 p0=argparse.ArgumentParser();p0.add_argument('--out',type=Path,default=Path('rotations.json'));a=p0.parse_args()
 a.out.parent.mkdir(parents=True,exist_ok=True)
 counts={'face_assignments':0,'local_combinations':0,'complement_planar':0}
 accepted=[];world=[]
 # Common-neighbour cyclic order is canonical up to permitted relabelling.
 for a0,b0 in it.product(range(6),repeat=2):
    counts['face_assignments']+=1
    Q=[local(j,tuple(i for i,k in ((g,a0),(h,b0)) if k==j)) for j in range(6)]
    for C in it.product(*Q):
       counts['local_combinations']+=1
       X=G0|set().union(*C);Y=E-X
       assert len(X)==24 and len(Y)==19 and REQ2<=Y
       assert {e for e in Y if p in e or q in e}=={edge(p,q)}
       assert plane(range(10),X)
       if plane(range(10),Y):
          counts['complement_planar']+=1
          accepted.append(dict(edges_part1=sorted(X),edges_part2=sorted(Y),n=10,positions=[a0,b0]))
 a.out.write_text(json.dumps(dict(counts=counts,ports=[[p,g],[q,h]],witnesses=accepted),indent=2)+'\n')
 print(counts)
if __name__=='__main__':main()
