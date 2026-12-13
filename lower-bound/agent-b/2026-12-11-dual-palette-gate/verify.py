"""Independently replay two trit NANDs and the switched palette-occupancy gate."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge
D=Path(__file__).parent
def K(U):return set(I.combinations(sorted(U),2))
def good(E,c,k):return all(type(x)==int and 0<=x<k for x in c) and all(c[u]!=c[v]for u,v in E)
def low(n,E,k,S):
 # Exact DSATUR, with colours of a displayed clique pinned by colour symmetry.
 assert K(S)<=E and len(S)<=k
 A=[set()for _ in range(n)]
 for u,v in E:A[u].add(v);A[v].add(u)
 C=[-1]*n
 for i,u in enumerate(S):C[u]=i
 def see(U,used):
  if not U:return True
  v=max(U,key=lambda x:(len({C[y]for y in A[x]if C[y]>=0}),len(A[x]&U),-x))
  F={C[y]for y in A[v]}
  for c in range(min(used+1,k)):
   if c in F:continue
   C[v]=c
   if see(U-{v},max(used,c+1)):return True
  C[v]=-1;return False
 return see(set(range(n))-set(S),len(S))
def outside(F,w):
 return sum((w[a]==w[b])<<i for i,(a,b)in enumerate(F))
def hall(E,T):
 R={u:u for e in E for u in e}
 for a,b in T:R[b]=a
 G={edge(R[a],R[b])for a,b in E}
 assert len(T)==3 and len({u for t in T for u in t})==6
 selected=next(w for w in (14,15)if (w,25)in T)
 C=[11,selected,16,17,19,20,21,22,24]
 assert K(C)<=G
 L={a:{b for b in C if edge(a,b)not in G}for a in (13,18,23)}
 assert L=={13:{24},18:{16},23:{16,24}}
 assert {(13,23),(18,23)}<=G
 # The clique consumes all nine. 13 and 18 each take their only
 # listed colour, and the two actual neighbours exhaust 23's list.
def face_edges(P,R):
 V={(x,y)for a,b in P for x,y in ((a,b),(b,a))};A=set()
 while V:
  begin=cur=min(V);S=set()
  while True:
   a,b=cur;S.add(a);V.remove(cur);N=R[b];cur=b,N[(N.index(a)-1)%len(N)]
   if cur==begin:break
  A|=K(S)
 return A
for Z in json.loads((D/'drawings.json').read_text()):
 name=Z['name'];n=Z['n'];k=Z['chi'];P=verify_pages(Z);F=set.union(*P)
 assert good(F,Z['word'],k) and not low(n,F,k-1,Z['lower_clique'])
 label=Z['source_labels'];X={edge(label[u],label[v])for u,v in F}
 for C in Z.get('clauses',[]):
  pairs=C['flags'];hall(X,[edge(label[a],label[b])for a,b in pairs])
  W=C['words'];assert set(map(int,W))==set(range(7))
  assert all(good(F,c,9)and outside(pairs,c)==int(m)for m,c in W.items())
 if 'flags' in Z:
  A,B,C,D0,Y=Z['flags']
  assert A[1]==B[1] and C[0]==D0[0] and A[0]==C[1] and B[0]==D0[1]
  r,x,u,v=C[0],A[1],A[0],B[0]
  assert edge(r,x) in F and edge(u,v) in F
  hall(X,[edge(label[a],label[b])for a,b in (A,Y,D0)])
  hall(X,[edge(label[a],label[b])for a,b in (B,Y,C)])
  # Edges rx and uv give four incompatible two-bit sets; the
  # independently replayed Hall obstructions give the last two.
  possible={m for m in range(32)if all((m&a)!=a for a in (3,12,5,10,25,22))}
  assert possible==set(map(int,Z['words']))
  assert all(good(F,c,9)and outside(Z['flags'],c)==int(m)for m,c in Z['words'].items())
 if 'reserve' in Z:
  U=verify_pages(Z['reserve']);H=set(map(tuple,Z['flags']))
  assert set.union(*U)==F|H and all(p<=q for p,q in zip(P,U))
  assert set.union(*(q-p for p,q in zip(P,U)))==H
  assert good(set.union(*U),Z['words']['0'],9)
  for i,u in enumerate(U):
   assert all([v for v in Z['reserve']['rot'][i][j] if edge(j,v) not in H]==Z['rot'][i][j]for j in range(n))
 if 'cofacial' in Z:
  A=[face_edges(p,r)for p,r in zip(P,Z['rot'])]
  B=Z.get('flags') or Z['clauses'][0]['flags']
  found=[[j for j in (0,1)if tuple(t)in A[j]]for t in B]
  assert all(set(a)<=set(b)for a,b in zip(Z['cofacial'],found))
 print(name,n,len(F),list(map(len,P)),f'chi={k}',flush=True)
