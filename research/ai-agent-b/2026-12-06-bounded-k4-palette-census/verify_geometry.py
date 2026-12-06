"""Independent literal checks of any available geometry audit rows."""
import argparse,gzip,itertools as I,json,collections
from pathlib import Path

def edge(u,v):return min(u,v),max(u,v)
def clique(A):return set(I.combinations(sorted(A),2))

def check(L,possible):
    G=[];recorded=set();K=collections.Counter()
    for i,q in enumerate(L):
       E=frozenset(map(tuple,q['edges']));n=q['n'];z=q['state']
       assert E in possible and E not in recorded
       recorded.add(E)
       if z=='isomorphic':
          r=q['representative'];P=q['mapping']
          assert 0<=r<i and sorted(P)==list(range(n)) and {edge(P[u],P[v]) for u,v in E}==G[r][0]
          v=G[r][1]
       elif z=='linking':
          s=q['proof'];a=s['a'];Y=set(s['Y']);M=s['merged_cliques']
          D={int(v) for v in M}
          assert len(Y)==8 and a not in Y and D=={y for y in Y if edge(a,y) not in E} and D and clique(Y)<=E
          for c0,W in M.items():
             c=int(c0);W=set(W);assert len(W)==8 and not W&(Y|{a}) and clique(W)<=E
             assert all(edge(c,v) in E or edge(a,v) in E for v in W)
          v=z
       elif z=='triangle_free_density':
          D=q['proof'];F=set(map(tuple,D['edges']));X={v for e in F for v in e}
          assert F<=E and len(F)>4*len(X)-8
          assert not any(clique(Y)<=F for Y in I.combinations(sorted(X),3))
          v=z
       elif z=='K9':
          D=set(q['proof']['clique']);assert len(D)==9 and clique(D)<=E
          v=z
       elif z=='K7+three':
          D=set(q['proof']['clique']);X=set(q['proof']['common'])
          assert len(D)==7 and len(X)==3 and not D&X and clique(D)<=E
          assert all(edge(u,v) in E for u,v in I.product(D,X))
          v=z
       else:v='unresolved'  # solver timeout or no portable proof
       G.append((E,v));K[v]+=1
    K['unlisted']=len(possible)-len(recorded)
    return K

if __name__=='__main__':
 from verify import census,literal_front
 p=argparse.ArgumentParser();p.add_argument('geometry',type=Path,nargs='+');p.add_argument('--screen',type=Path);a=p.parse_args()
 Q=[]
 for g in a.geometry:
    with gzip.open(g,'rt') as f:Q.extend(json.load(f))
 if a.screen:
    z=json.loads(a.screen.read_text());E={frozenset(map(tuple,q['edges'])):q for q in z['possible']}
 else:
    _,L=census();_,E=literal_front(L)
 S=check(Q,E);assert S["unlisted"]==S["unresolved"]==0;print(S)
