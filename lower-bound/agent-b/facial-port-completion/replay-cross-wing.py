"""Replay real cross-wing Hall obstruction, proper patterns, and ablations."""
import runpy
from itertools import permutations
from pathlib import Path
P=Path(__file__).resolve().parent
Y=runpy.run_path(str(P/'replay-native-ports.py'))
read=Y['read'];check=Y['check']
A,B=read('four-aperture-0'),read('four-aperture-1')
G=read('four-port-glue-54');base,faces=check(G)
N=G['n'];U=G['ports'];M=G['second_map'];R={v:u for u,v in enumerate(M)}
left=set(range(29))-set(U);right=set(M)-set(U);E=set.union(*base)
def proper(w,F):assert all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in F)
def kfree(F,k):
 A=[set()for u in range(N)]
 for u,v in F:A[u].add(v);A[v].add(u)
 def hit(U,s):
  while len(U)>=s:
   u=U.pop()
   if s==1 or hit(U&A[u],s-1):return True
  return False
 return not hit(set(range(N)),k)
for n in (299,302):
 Z=read(f'cross-wing-{n}');P0,_=check(Z);F=set.union(*P0)
 C=set(map(tuple,Z['added']));assert F==E|C and E.isdisjoint(C)and n==len(F)
 assert all(u in left and v in right for u,v in C)
 assert set(map(tuple,Z['transfers']))==((P0[0]^base[0])&E)
 assert kfree(F,8)
 for w,p in zip(Z['patterns9'],([0,1,2,0],[0,1,2,2],[0,1,2,3])):
  assert len(w)==N and [w[u]for u in U]==p;proper(w,F)
 if n==299:
  H=Z['hall'];a,b=H['left'],H['right']
  assert [a[u]for u in U]==[b[u]for u in U]==[0,1,2,3]
  proper(a,A['edges']);proper(b,B['edges']);assert set(a)==set(b)==set(range(9))
  assert {a[u]for u,v in C}=={6}and {b[R[v]]for u,v in C}==set(range(4,9))
  def survives(T):return sum(all(a[u]!=h[b[R[v]]-4]for u,v in T)for h in permutations(range(4,9)))
  assert survives(C)==0 and all(survives(C-{e})==24 for e in C)
  assert {tuple(e)for e,w in Z['ablations']}==C
  for (u,v),w in Z['ablations']:
   proper(w,F-{(u,v)});assert w[u]==w[v]
   assert w[:29]==a and all(w[M[u]]==b[u]for u in U)
 print('54',n,list(map(len,P0)),len(Z['transfers']),'transferred original owners')
