"""Standard-library replay of an actual reader and the fixed boundary check."""
import json,itertools as I

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def edges(d):
 E=set(map(tuple,d['edges']));n=d['n']
 assert len(E)==len(d['edges'])and all(0<=a<b<n for a,b in E)
 return E
def geom(d):
 E=edges(d);n=d['n'];P=[set(map(tuple,p))for p in d['pages']]
 assert len(P)==2 and P[0]|P[1]==E and not(P[0]&P[1])
 assert len(d['rot'])==2
 for F,R in zip(P,d['rot']):
  assert len(R)==n and all(len(a)==len(set(a))for a in R)
  A={(a,b)for v,w in F for a,b in [(v,w),(w,v)]}
  assert A=={(u,v)for u,row in enumerate(R)for v in row}
  V=set(range(n))
  while V:
   u=V.pop();W=[u]
   for v in W:
    for a in R[v]:
     if a in V:V.remove(a);W.append(a)
   Q={a for a in A if a[0]in W};m=len(Q)//2;f=0
   while Q:
    s=z=next(iter(Q));f+=1
    while z in Q:
     Q.remove(z);x,y=z;z=y,R[y][R[y].index(x)-1]
    assert z==s
   if m:assert len(W)-m+f==2
 return E,P
def proper(E,n,w,k):
 assert len(w)==n and set(w)==set(range(k))and all(w[a]!=w[b]for a,b in E)
def colourable(Z,E,k):
 A={u:{v for v in Z if v!=u and e(u,v)in E}for u in Z};W={}
 def walk(t):
  if len(W)==len(Z):return True
  F={u:{W[v]for v in A[u]if v in W}for u in Z if u not in W}
  u=max(F,key=lambda u:(len(F[u]),len(A[u]),-u))
  for c in range(min(t+1,k)):
   if c not in F[u]:
    W[u]=c
    if walk(max(c+1,t)):return True
    W.pop(u)
  return False
 return walk(0)

def face_lengths(R):
 Q={(u,v)for u,row in enumerate(R)for v in row};F=[]
 while Q:
  a=b=next(iter(Q));L=[]
  while b in Q:
   Q.remove(b);u,v=b;L.append(u);b=(v,R[v][R[v].index(u)-1])
  assert a==b
  F.append(len(L))
 seen={0};stack=[0]
 for u in stack:
  for v in R[u]:
   if v not in seen:seen.add(v);stack.append(v)
 assert len(seen)==len(R)
 return sorted(x for x in F if x!=3)

if __name__=='__main__':
 from pathlib import Path
 D=json.loads(Path(__file__).with_name('graph.json').read_text())
 d=D['reader'];E,P=geom(d);n=d['n'];m=d['native_base']['n'];O=set(range(m));X=list(range(m,n))
 assert n==26 and m==23 and [len(p)for p in P]==[70,71]
 assert len(D['reader']['native_base']['edges'])==118
 G=set(map(tuple,d['native_base']['edges']));assert G=={(u,v)for u,v in E if u in O and v in O}
 proper(E,n,d['word9'],9);assert not colourable(range(m),G,8);assert K(X)<=E
 w=d['refuted_base_word'];proper(G,m,w,9)
 lists=[sorted(set(range(9))-{w[u]for u in O if e(u,v)in E})for v in X]
 assert lists==d['reader_lists']
 assert not any(all(c in L for c,L in zip(C,lists))for C in I.permutations(range(9),3))
 b=D['two_mode_chart'];F,Q=geom(b);proper(F,b['n'],b['word9'],9)
 assert b['n']==23 and len(F)==120
 slack=6*b['n']-12-len(F);assert slack==6
 lens=[face_lengths(R)for R in b['rot']];assert lens==[[4,6],[4,4]]
 assert [sum(x-3 for x in row)for row in lens]==[3*b['n']-6-len(q)for q in Q]
 print(n,len(E),[len(p)for p in P],'exact nine; nonextending old lists',lists)
 print(b['n'],len(F),'slack',slack,'nontriangular faces',lens)
