"""Independent standard-library replay of labelled planar rotations and colour equalities."""
import itertools as it,json,sys
from pathlib import Path

def edge(u,v):return tuple(sorted((u,v)))
def edges(U):return {edge(*f)for f in U}
def K(V):return set(it.combinations(sorted(V),2))
def component(V,E,x):
 N={u:set()for u in V}
 for u,v in E:
  assert u in N and v in N
  N[u].add(v);N[v].add(u)
 S={x};Q=[x]
 while Q:
  for y in N[Q.pop()]-S:S.add(y);Q.append(y)
 return S

def rotation(n,E,R):
 assert len(R)==n
 D={(i,j)for i,W in enumerate(R)for j in W}
 assert len(D)==2*len(E) and edges(D)==E
 assert all(0<=i<n and 0<=j<n and i!=j and (j,i) in D for i,j in D)
 assert len(D)==sum(map(len,R))
 F=sum(not W for W in R)
 while D:
  u,v=start=min(D)
  while (u,v)in D:
   D.remove((u,v));C=R[v];u,v=v,C[(C.index(u)+1)%len(C)]
  assert (u,v)==start;F+=1
 U=set(range(n));c=0
 while U:
  U-=component(range(n),E,min(U));c+=1
 assert n-len(E)+F==2*c

def word(n,E,w,k=9):
 assert len(w)==n and all(w[u] in range(k)for u in range(n))
 assert all(w[u]!=w[v]for u,v in E)

def kcolour(V,E,k,pair=None):
 V=sorted(V)
 if pair:
  x,y=sorted(pair);assert edge(x,y)not in E
  E=edges((x if u==y else u,x if v==y else v)for u,v in E);V.remove(y)
 N={u:set()for u in V}
 for u,v in E:N[u].add(v);N[v].add(u)
 B={u:0 for u in V}
 # Degree and forbidden-hue priority, trying only one unused hue.
 def rec(T,used):
  if not T:return True
  v=max(T,key=lambda u:(B[u].bit_count(),len(N[u]&T),len(N[u]),-u));b=B[v]
  for c in range(min(k,used+1)):
   m=1<<c
   if b&m:continue
   Q={u for u in N[v]&T if not B[u]&m}
   for u in Q:B[u]|=m
   if rec(T-{v},max(used,c+1)):return True
   for u in Q:B[u]^=m
  return False
 return rec(set(V),0)

def hereditary(T,P,E):
 k=len(T);assert P[0]==-1 and all(0<=P[j]<j for j in range(1,k))
 Kids=[[]for _ in T];owned=[set()for _ in T];present=set()
 for j,V in enumerate(T):
  sep=V&T[P[j]]if P[j]>=0 else set();assert V&present==sep
  present|=V
  if j:Kids[P[j]].append(j)
 edge_rem=E.copy()
 for j,V in enumerate(T):
  owned[j]=K(sorted(V))&edge_rem;edge_rem-=owned[j]
 assert not edge_rem
 tab=[None]*k;low=-10**9
 for b in reversed(range(k)):
  V=sorted(T[b]);idx={u:i for i,u in enumerate(V)};p=sorted(T[b]&T[P[b]])if b else [];ptr=[idx[u]for u in p]
  kidmaps=[(j,[idx[u]for u in sorted(T[j]&T[b])])for j in Kids[b]]
  def proj(M,A):return sum(((M>>j)&1)<<q for q,j in enumerate(A))
  fresh=sum(1<<i for i,u in enumerate(V)if u not in p)
  W=[0]*len(V)
  for u,v in owned[b]:W[idx[v]]|=1<<idx[u];W[idx[u]]|=1<<idx[v]
  val=[0]*(1<<len(V));out=[[low]*4 for _ in range(1<<len(p))]
  for m in range(1<<len(V)):
   if m:
    b0=m&-m;i=b0.bit_length()-1;S=m^b0;val[m]=val[S]+(W[i]&S).bit_count()
   f=(fresh&m).bit_count();A=[low]*4;A[min(3,f)]=val[m]-6*f
   for j,J in kidmaps:
    B=tab[j][proj(m,J)];C=[low]*4
    for u in range(4):
     if A[u]<=low:continue
     for v in range(4):
      if B[v]>low:
       w=min(3,u+v);C[w]=max(C[w],A[u]+B[v])
    A=C
   C=out[proj(m,ptr)]
   for u in range(4):C[u]=max(C[u],A[u])
  tab[b]=out
 return tab[0][0]

def pent(L,R):return K(L)|edges(zip(R,R[1:]+R[:1]))|{edge(u,v)for u,v in it.product(L,R)}
def check(z):
 n=z['n'];E=edges(z['edges']);s=z['native_prefix'];P=[edges(s['edges_part1']),edges(s['edges_part2'])]
 assert n==336 and len(E)==1979 and len(P[0]|P[1])==297 and s['n']==56
 assert not P[0]&P[1] and P[0]|P[1]==edges(s['edges']) and P[0]|P[1]<=E
 for A,B in zip(P,s['rotations'],strict=True):rotation(56,A,B)
 word(56,edges(s['edges']),s['nine'],9)
 F=K(range(10))-{(5,8),(5,9),(6,8),(6,9)}
 assert E&K(range(10))==F
 T=edges(s['edges'])
 for i,a in enumerate(z['arms']):
  q=a['actual_probe'];seq=a['rank_steps'];S=seq[0]['nodes'];V=set(S);D=pent(S[:6],S[6:])
  for b in seq[1:]:
   u,v=b['old'];f=edge(u,v);U=b['nodes'];L=set(b['left']);R=set(b['right'])
   assert f in D and not set(U)&V and L|R==set(U) and not L&R
   D.remove(f)
   if b['kind']=='repeat':assert len(U)==8;B0=K(U)
   else:assert b['kind']=='terminal' and len(U)==10;B0=pent(U[:5],U[5:])
   D|=B0|{edge(u,w)for w in L}|{edge(v,w)for w in R};V|=set(U)
   # Identifying an equal old port pair in eight colours would recover
   # a K9 in a repeat, or a K6 joined to C5 in a terminal.
  assert V==set(a['body_vertices']) and D==edges(a['rank_body_edges'])
  assert V&set(range(10))==set(s['frame']['anchors'][i]) and len(V&set(range(10)))==4
  Y={edge(q,u)for u in V-set(a['actual_fan'])}|{edge(u,w)for u,w in it.product(a['actual_fan'],(8,9))}
  T|=D|Y
 assert E==T
 # The old K6 consumes six colours. Some missing cross pair must
 # match; its actual donor would then lose that hue everywhere.
 word(n,E,z['ten'],10)
 ans=hereditary(list(map(set,z['bags'])),z['parents'],E)
 assert ans==z['inherited']==[0,-6,-11,-15]
 print('Exact ten on 336/1979; native 56/297 retained; induced Euler score -15')
if __name__=='__main__':check(json.loads(Path(__file__).with_name('target-336-1979.json').read_text()))
