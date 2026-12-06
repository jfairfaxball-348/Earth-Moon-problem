"""Independent bitset replay of the exactly-two edge replacement search."""
from pathlib import Path
from itertools import combinations
import json
from replay_saturated_two_gap import verify

def run(q):
 n=q['n'];V=tuple(range(n));E=set(map(tuple,q['edges']))
 all_pairs=set(combinations(V,2));N=tuple(sorted(all_pairs-E));index={e:i for i,e in enumerate(N)}
 assert n==26 and len(E)==144 and len(N)==181
 A=tuple(combinations(range(len(N)),2))
 bit={t:i for i,t in enumerate(A)};inc=[0]*len(N)
 for i,(a,b)in enumerate(A):inc[a]|=1<<i;inc[b]|=1<<i
 L=(1<<len(A))-1;C=[];O=[]
 for P in q['partitions']:
  assert len(P)<=9 and sorted(v for L0 in P for v in L0)==list(V)
  m={tuple(sorted((u,v)))for J in P for u,v in combinations(J,2)}
  z=0
  for v in m-E:z|=inc[index[v]]
  C.append((m&E,z))
 for t,P in q['obstructions']:
  W=set(map(tuple,P));assert W<=all_pairs and verify(W,t)
  J=tuple(sorted(index[v]for v in W-E))
  bad=L if not J else inc[J[0]] if len(J)==1 else 1<<bit[J] if len(J)==2 else 0
  if bad:O.append((W&E,bad))
 missing=list(combinations(sorted(E),2))
 for Q in missing:
  S=set(Q);permit=L
  for W,out in C:
   if W<=S:permit&=out
   if not permit:break
  if not permit:continue
  for W,ban in O:
   if W.isdisjoint(S):permit&=~ban
   if not permit:break
  assert not permit, ('unverified replacement',Q,A[(permit&-permit).bit_length()-1])
 print('verified',len(missing),len(A),len(missing)*len(A),'labelled replacements')
 print('supports',len(C),len(q['obstructions']))
if __name__=='__main__':
 run(json.loads(Path(__file__).resolve().with_name('star_swap2_labels.json').read_text()))
