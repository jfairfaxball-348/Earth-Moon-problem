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
 for W,R in zip(P,z["rotations"],strict=True):rotation(n,W,R)
 word(n,E,z["nine"]);return E

def dens(z,E):
 B=list(map(set,z['bags']));P=z['parents']
 assert P[0]==-1 and len(B)==len(P) and all(0<=p<i for i,p in enumerate(P)if i)
 assert set.union(*B)==set(range(z['n']))
 for u in range(z['n']):
  ix=[i for i,W in enumerate(B)if u in W];assert all(P[i] in ix for i in ix[1:])
 assert all(any({u,v}<=W for W in B)for u,v in E)
 assert density(E,B,P)==z['inherited']==-15

def compact(z):
 E=chart(z);T=z['exact'];N=T['n'];F=edges(T['edges']);a,b=T['reserves'];assert (a,b)==(0,1)
 groups=T['groups'];s=len(groups);assert s%2 and s>=3 and len(set(sum(groups,[])))==8*s
 Y=T['cycles'];assert Y==[U[:2]for U in groups]
 expect=set()
 for U in groups:
  assert len(U)==8;expect|=K(U+[a,b])-{edge(a,U[0]),edge(b,U[1])}
 R=edges((Y[i][j],Y[(i+1)%s][j])for i in range(s)for j in (0,1))
 expect|=R;assert F==expect and E|edges(z['remaining'])==F and E.isdisjoint(edges(z['remaining']))
 assert E>=R and len(F)-len(E)==2*s;word(N,F,T['ten'],10);dens(T,F)
 # A ten-vertex selector consumes a matching pair of one type in nine.
 # A physical edge on the cycle forbids two neighbours choosing the same type.
 print(f'Exact ten {N}/{len(F)}; verified native {N}/{len(E)} preserves both full cross cycles.')

def signed(z):
 E=edges(z['edges']);n=z['n'];a,b=z['hubs'];L=z['selectors'];Y=z['choices'];C=z['signed_clauses']
 assert len(L)==5 and Y==[[[X[0],X[2]],[X[1],X[3]]]for X in L]
 F=set()
 for W,U in zip(L,Y,strict=True):F|=K([a,b]+W)-edges((h,v)for h,V in zip([a,b],U,strict=True)for v in V)
 F|=edges((u,v)for i,j,k in C for u,v in it.product(Y[i][k],Y[j][k]))
 assert F==E and (n,len(E))==(42,225)
 assert all(any(w[i]==w[j]==k for i,j,k in C)for w in it.product((0,1),repeat=5))
 word(n,E,z['ten'],10);dens(z,E)
 print('Exact ten 42/225: six signed clauses with a genuine contradiction.')
z=json.loads(Path('actual-10-41-cut-four-0-0.json').read_text())
P=list(map(edges,[z['edges_part1'],z['edges_part2']]))
E=edges(z['edges']);assert E==P[0]|P[1] and not P[0]&P[1]
assert E==K(range(10))-{(0,2),(0,4),(1,3),(1,5)}
for W,R in zip(P,z['rotations'],strict=True):rotation(10,W,R)
for a,b,h in [(0,2,1),(1,3,0),(0,4,1),(1,5,0)]:
 assert b not in component(set(range(10))-{h},{f for f in P[0] if h not in f},a)
for f in Path('.').glob('native-ring*.json'):compact(json.loads(f.read_text()))
signed(json.loads(Path('exact-42-225.json').read_text()))
