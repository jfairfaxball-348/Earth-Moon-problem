"""Portable reconstruction and triangle-debt screen for the alternating ring."""
import collections,itertools as I,json
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def build(c,D):
 kinds=[D['large']if i%2 else D['compact']for i in range(c)]
 assert c>=8 and c%2==0
 n0=27*c//2;R=list(range(n0,n0+c));z=n0+c;k=z+1
 pos=[1+2*((i*c//8)%(c//2))for i in range(4)]
 E=set();B=[];S=[];W=set();C=0
 for i,d in enumerate(kinds):
  m={j:C+j for j in range(d['body'])};C+=len(m);F=collections.defaultdict(list)
  for p,u in d['flags']:F[p].append(m[u])
  pp=sorted(F);m[pp[0]]=R[(i-1)%c];m[pp[1]]=R[i];h=z if i in pos else None
  if h is not None:m[pp[2]]=h
  H={e(m[u],m[v])for u,v in d['edges']if u in m and v in m}
  E|=H;X=[F[p]for p in pp[:2]]
  if h is not None:X+=F[pp[2]]
  B.append(X)
  if i%2==0:
   V0=[C-d['body']+j for j in range(5)]
   W|={e(R[(i-1)%c],V0[u])for u in (2,4)}
   W|={e(R[i],V0[u])for u in (1,4)}
 def attach(r,U):
  nonlocal k
  M=dict(zip(D['selector']['names'],U));M[11]=r
  for a in range(11):
   if a not in M:M[a]=k;k+=1
  E.update(e(M[a],M[b])for a,b in D['selector']['edges'])
  S.append(M)
 for i in range(c):
  a,b=B[i][1];u,v=B[(i+1)%c][0];attach(R[i],[a,u,b,v])
 attach(z,[B[i][2]for i in pos])
 assert k==43*c//2+8 and len(E)==257*c//2+69 and len(W)==2*c
 return k,E,W,pos
def verify_gadgets(D):
 for mode in ['compact','large']:
  d=D[mode];n=d['body'];V=set(range(n));E=set(map(tuple,d['edges']))
  O={f for f in E if max(f)<n};N={a for p,a in d['flags']}
  assert len(N)==5
  assert all(O&set(I.combinations(s,2))for s in I.combinations(sorted(V),3))
  U={u for u in V if all(e(u,v)in O for v in V-{u})}
  assert not U&N
  if n==11:
   assert len(U)==6 and N==V-U
   assert all(sum(u in f for f in O if set(f)<=N)==2 for u in N)
   assert sum(set(f)<=N for f in O)==5
  else:assert n==16 and len(U)==1
  for p,a in d['flags']:
   assert e(p,a)not in E
   assert all(e(p,u)in E for u in V-{a}if e(a,u)not in O)
 S=D['selector'];E=set(map(tuple,S['edges']))
 P={f for f in I.combinations(range(12),2)if f[1]>=5 or (f[0]-f[1])%5 in(1,4)}
 assert S['root']==11 and S['names']==[0,1,5,6] and E==P-{e(11,u)for u in S['names']}
def main():
 D=json.loads(Path(__file__).with_name('graph.json').read_text())
 verify_gadgets(D)
 ex=D['example'];c=ex['c']
 n,E,W,p=build(c,D)
 assert n==ex['n'] and p==ex['extra_at']
 w=ex['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
 A=[set()for _ in range(n)]
 for u,v in E:A[u].add(v);A[v].add(u)
 assert W<=E and all(len(A[u]&A[v])==1 for u,v in W)
 degree=collections.Counter(u for f in W for u in f)
 assert max(degree.values())==2
 d=6*n-12-len(E)
 assert 4*d<len(W)
 print(n,len(E),'weak edges',len(W),'triangle-debt lower bound',(len(W)+3)//4,'available',d)
if __name__=='__main__':main()
