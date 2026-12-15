"""Standard-library certificate replay for the two quiet-rung branches."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from collections import Counter
import json,sys
HERE=Path(__file__).resolve().parent
def load(path):return json.loads(Path(path).read_text())
def cap(n): return n*(n-1)//2 if n<3 else 3*n-6
def bits(s):
 while s:
  a=s&-s;yield a.bit_length()-1;s^=a
def subdivision(K):
 G={}
 for a,b in K:G.setdefault(a,set()).add(b);G.setdefault(b,set()).add(a)
 while (v:=next((v for v in G if len(G[v])==2),None)) is not None:
  a,b=G.pop(v)
  if b in G[a]:return False
  G[a].remove(v);G[b].remove(v);G[a].add(b);G[b].add(a)
 S=set(G)
 if len(S)==5:return all(G[v]==S-{v}for v in S)
 if len(S)!=6:return False
 W=G[next(iter(S))]
 return len(W)==3 and all(G[v]==(S-W if v in W else W)for v in S)
def literal(n,K):
 N=[0]*n
 for u,v in K:N[u]|=1<<v
 W=[s for s in N if s.bit_count()>=3]
 for i,j in combinations(range(len(W)),2):
  z=W[i]&W[j]
  if z.bit_count()>=3 and any((z&k).bit_count()>=3 for k in W[j+1:]): return True
 return False
def verify_rot(n,E,R):
 assert len(R)==n
 P={(u,v)for u,row in enumerate(R)for v in row};assert P=={f for u,v in E for f in [(u,v),(v,u)]}
 assert sum(map(len,R))==len(P)
 rem=set(range(n))
 while rem:
  stack=[min(rem)];rem.remove(stack[0])
  for u in stack:
   for v in R[u]:
    if v in rem:rem.remove(v);stack.append(v)
  Q={(u,v)for u in stack for v in R[u]};m=len(Q)//2;f=not Q
  while Q:
   u,v=z=min(Q);f+=1
   while (u,v) in Q:
    Q.remove((u,v));u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
   assert (u,v)==z
  assert len(stack)-m+f==2
def main():
 d=load(sys.argv[1]);n=d['n'];R=set(map(tuple,d['edges']))
 assert n==24 and len(R)==126 and d['anchors']==[0,7,3]
 X=7; E=sorted(R); allm=(1<<n)-1
 members=[tuple(m[j]for j in (1,6,2,4,5,8,9))for m in (dict(enumerate(range(10))),*(dict(a)for a in d['maps']))]
 R0=set(combinations([0,3,7],2))
 for M in members:
  Q=set(combinations(sorted(set(M)|{0,3,7}),2))
  Q-={tuple(sorted(e))for e in zip([0,7,3],M)}
  R0|=Q
 for q in (0,2):R0|=set(combinations(sorted(M[q]for M in members),2))
 assert R0==R
 C={(m,A):set(map(tuple,K))for m,A,K in load(HERE/'crossing-cuts.json')};assert len(C)==61
 stats=[Counter(),Counter()];survive={}
 for mode in range(2):
  for S in combinations_with_replacement(range(40),3):
   if sum((s>>1)&1 for s in S)!=(3 if mode else 1):continue
   M=sum((1<<v)for z,V in zip(S,members) for j,v in enumerate(V) if (j<3 and z>>j&1) or (j>=3 and j-3<z//8))
   for z in (0,1,8,9): # anchor sites 0 and 3
    A=M|z;B=allm^A
    T=0 if mode else 1<<X;L=A|T
    deg=lambda mask:sum((mask>>u&1) and (mask>>v&1)for u,v in E)
    total=min(deg(L),cap(L.bit_count()))+min(deg(B),cap(B.bit_count()))
    stats[mode]['states']+=1
    if total+cap(n)<len(E):stats[mode]['Euler']+=1;continue
    K={(u,v)for u,v in E if ((A>>u^A>>v)&1)and(mode or X not in (u,v))}
    K0={ (u,v) if A>>u&1 else (v,u) for u,v in K}
    if literal(n,K0):stats[mode]['literal']+=1;continue
    if (mode,A) in C:
      D=C.pop((mode,A));assert D<=K and subdivision(D)
      stats[mode]['subdivision']+=1;continue
    survive[mode,A]=K
    stats[mode]['live']+=1
    if mode:assert B.bit_count()<=4
 assert not C
 assert list(map(dict,stats))==[dict(states=16800,Euler=3024,literal=13527,subdivision=57,live=192),dict(states=6160,Euler=4364,literal=1782,subdivision=4,live=10)]
 for s in load(HERE/'cut-seeds.json'):
  Q=[set(map(tuple,p))for p in s['pages']]
  assert len(Q)==2 and not Q[0]&Q[1] and Q[0]|Q[1]<=R
  assert set(map(tuple,s['missing']))==R-Q[0]-Q[1]
  assert survive[tuple(s['cut'])]<=Q[1] and list(map(len,Q)) in ([60,62],[59,63])
  for p,r in zip(Q,s['rot']):verify_rot(n,p,r)
 g=load(Path(sys.argv[1]).with_name('distributed-47.json'));F=set(map(tuple,g['edges']))
 O=g['outputs'];K={tuple(sorted((O[i][k],O[j][k])))for i,j,k in g['comparisons']if k==2}
 for s,count in zip(load(HERE/'cross-seeds.json'),(1,2),strict=True):
  assert g['word10']==s['word10'] and F==set(map(tuple,s['edges']))
  a,b=[set(map(tuple,p))for p in s['pages']];W=a|b
  assert not a&b and W<=F and len(W&K)==count and len(W)==248-count
  assert set(map(tuple,s['missing']))==F-W
  for q,r in zip((a,b),s['rot']):verify_rot(47,q,r)
 print([dict(s)for s in stats]);print('Both 122-edge cut seeds and the 1- and 2-cross-bridge seeds replayed.')
if __name__=='__main__':main()
