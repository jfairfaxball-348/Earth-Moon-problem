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

def density(E,bags,parents):
 # Maximum over >=3 actual labels, truncated cardinality; charge each edge
 # and each label exactly at its first owning bag.
 n=len(bags);kids=[[]for _ in bags];Vset=[set(b)for b in bags]
 for i,j in enumerate(parents):
  if i:kids[j].append(i)
 def walk(i):
  B=Vset[i];S=B&Vset[parents[i]] if i else set();W=B-S;F={f for f in E if set(f)<=B and not set(f)<=S}
  sub=[(Vset[j]&B,walk(j))for j in kids[i]];tb={}
  for mask in range(1<<len(B)):
   X={j for k,j in enumerate(sorted(B))if mask>>k&1};t=min(3,len(X&W));w=sum(set(f)<=X for f in F)-6*len(X&W);D={t:w}
   for Ss,U in sub:
    if not D:break
    V={}
    for a,b in D.items():
     for k in range(4):
      nxt=U.get((frozenset(Ss&X),k),-10**6)
      if nxt<=-10**6:continue
      k1=min(3,a+k);V[k1]=max(V.get(k1,-10**6),b+nxt)
    D=V
   for k,w in D.items():
    q=(frozenset(S&X),k);tb[q]=max(w,tb.get(q,-10**6))
  return tb
 return walk(0)[(frozenset(),3)]

def chart(z):
 n=z['n'];P=list(map(edges,[z['edges_part1'],z['edges_part2']]));E=edges(z['edges'])
 assert P[0]|P[1]==E and not P[0]&P[1]
 assert all(0<=u<v<n for u,v in E)
 for W,R in zip(P,z['rotations'],strict=True):rotation(n,W,R)
 word(n,E,z['nine']);return E

def certificate(z):
 n=z['n'];E=edges(z['edges']);H=set(z['hubs'])
 L=z['selector_pairs'];s=len(L);assert len(H)==2 and s%2==1 and s>=3
 A=z['native'];F0=chart(A);B=A['source'];F=chart(B)
 assert F|{tuple(sorted(H))}=={f for f in F0 if max(f)<B['n']}
 assert F0=={f for f in E if max(f)<A['n']}
 assert L==B['selector_pairs'] and H==set(B['hubs'])
 S=z['selectors'];assert len(S)==s and all(len(V)==10 for V in S)
 for i,V in enumerate(S):
  assert E&K(V)==F&K(V)==K(V)-edges(L[i])
  assert len(set(sum(L[i],[])))==4
 obligations={(i,(i+1)%s,a,b)for i in range(s)for a,b in it.product((0,1),repeat=2)}
 R={}
 for t,f in B['cross_routes']:
  i,j,a,b=t;assert edge(*f)in F and edge(*f) in edges(it.product(L[i][a],L[j][b]))
  assert tuple(t)not in R;R[tuple(t)]=f
 assert set(R)==obligations
 D={tuple(x['slot']):x for x in z['donors']};assert set(D)=={(i,j)for i in range(s)for j in (0,1)}
 Used=set();Union=F.copy()
 for (i,j),x in D.items():
  U=x['clique'];V=x['ring'];Y=x['pair'];Q=set(U+V);W=edges(x['local_edges'])
  assert Y==L[i][j] and len(U)==6 and len(V)==5 and len(Q)==11 and H<=Q
  assert (Q-H).isdisjoint(Used);Used|=Q-H
  assert W<=E and len(W)==59 and len(Q|set(Y))==13
  rank=K(U)|edges(it.product(U,V))|edges(zip(V,V[1:]+V[:1]))
  assert W&K(Q)==rank and not W&edges(it.product(H,Y))
  assert W-rank=={f for f in W if f in edges(it.product(Q-H,Y))}
  assert all({edge(u,v)for u in Y}&W for v in Q-H)
  Union|=W
 assert Union==E
 for x in A['donors']:
  assert D[tuple(x['slot'])]==x and edges(x['local_edges'])<=F0
 # A hypothetical nine-word supplies a match in each selector. Its hue
 # must occur on one reserve, because its full rank-nine donor uses every
 # hue and all nonreserve vertices see one of the two matching terminals.
 # The literal cross contacts force successive chosen hues to differ:
 # this would two-colour an odd cycle.
 assert (n,len(E))==(28*s+2,163*s+1)
 word(n,E,z['ten'],10)
 bags=list(map(set,z['bags']));P=z['parents']
 assert len(P)==len(bags) and P[0]==-1 and all(0<=j<i for i,j in enumerate(P)if i)
 assert set.union(*bags)==set(range(n))
 for u in range(n):
  ids=[i for i,B0 in enumerate(bags)if u in B0]
  assert all(P[i] in ids for i in ids[1:])
 assert all(any({u,v}<=B0 for B0 in bags)for u,v in E)
 d=density(E,bags,P);assert d==z['inherited'] and d<=-12
 print(f'Exact ten {n}/{len(E)}; literal two-layer prefix {A["n"]}/{len(F0)}, {len(A["donors"])} full rank-nine donors, inherited score {d}.')
if __name__=='__main__':
 for f in sorted(Path('.').glob('rank9-aligned-*.json')):certificate(json.loads(f.read_text()))
