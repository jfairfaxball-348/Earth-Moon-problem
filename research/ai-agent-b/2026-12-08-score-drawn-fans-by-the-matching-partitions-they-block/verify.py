import itertools as it,json
from pathlib import Path
def e(u,v):return tuple(sorted((u,v)))
def es(P):return set(map(tuple,P))
def K(V):return set(it.combinations(sorted(V),2))
def X(A,B):return {e(u,v)for u,v in it.product(A,B)}
def planar(n,P,R):
 T={(a,b)for a,S in enumerate(R)for b in S};assert len(R)==n and len(T)==2*len(P) and {e(a,b)for a,b in T}==P
 assert all(len(S)==len(set(S))and a not in S for a,S in enumerate(R))and all((b,a)in T for a,b in T)
 f=sum(not S for S in R)
 while T:
  a,b=t=min(T);f+=1
  while (a,b)in T:
   T.remove((a,b));S=R[b];a,b=b,S[(S.index(a)+1)%len(S)]
  assert (a,b)==t
 V=set(range(n));c=0
 while V:
  c+=1;L=[V.pop()]
  for u in L:
   for v in V&set(R[u]):V.remove(v);L.append(v)
 assert n-len(P)+f==2*c
def word(C,n,E,k):
 assert len(C)==n and all(0<=t<k for t in C) and all(C[u]!=C[v]for u,v in E)

def count_matchings(q,E):
 D=set(range(17));A=sorted(q['roots']);assert A==list(range(17,21)) and K(A)<=E
 J=E & K(D);assert J==es(q['kept_donor']) and all(K(a)&J for a in it.combinations(D,3))
 miss={x:{y for y in D-{x}if e(x,y)not in J}for x in D}
 def partitions(R):
  if not R:yield [];return
  x=min(R)
  for y in sorted(miss[x]&R):
   for P in partitions(R-{x,y}):yield [(x,y)]+P
 count=ok=0;fail=[0]*17; kept=set()
 for s in sorted(D):
  for C in partitions(D-{s}):
   P=[(s,)]+C
   assert len(P)==9
   B=[sum(1<<i for i,G in enumerate(P) if all(e(a,u)not in E for u in G))for a in A]
   def fits(U,M):
    if not U:return True
    k=U[0]&~M
    while k:
     b=k&-k;k-=b
     if fits(U[1:],M|b):return True
    return False
   count+=1;q0=fits(sorted(B,key=int.bit_count),0);ok+=q0;fail[s]+=1-q0
   if q0:kept.add((s,tuple(C)))
 return count,ok,fail,kept

def read(name):
 q=json.loads(Path(__file__).with_name(name).read_text())
 E=es(q['edges']);P=list(map(es,[q['edges_part1'],q['edges_part2']]))
 assert not P[0]&P[1] and P[0]|P[1]==E and (q['n'],len(E))==(21,114)
 assert list(map(len,P))==[57,57]
 for i,R in enumerate(q['rotations']):planar(21,P[i],R)
 word(q['nine'],21,E,9)
 return q,E,count_matchings(q,E)

if __name__=='__main__':
 s,S,(n,a,p,A)=read('seed-21-114-31908.json')
 t,T,(m,b,q,B)=read('fan-21-114-25536.json')
 assert s['kept_donor']==t['kept_donor'] and s['roots']==t['roots']
 assert n==m==35616 and a==31908 and b==25536
 assert q==t['blocked_by_actual_singleton']
 print('Surviving partitions:',a,b)
 print('Intersection:',len(A&B),'seed-only:',len(A-B),'new-only:',len(B-A))
 print('Actual edges replaced:',len(S-T),len(T-S))
 print('New layout blocked by singleton label:',q)
