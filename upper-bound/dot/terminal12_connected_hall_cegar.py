"""Exploratory labelled SAT coverage of terminal n12 max pair flags.
Every Hall partition cut valid independently of actual graph or exterior lists.
"""
import sys,itertools as I,random,time,json
import networkx as nx
from pysat.solvers import Solver
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
N=int(sys.argv[1])if len(sys.argv)>1 else 12
LIMIT=int(sys.argv[2])if len(sys.argv)>2 else 20000
LO=N-9;HI=N-6
P=IDPool();s=Solver(name='cadical195')
D={(a,b):P.id(('D',a,b))for a,b in I.combinations(range(N),2)}
def edge(a,b):return D[tuple(sorted((a,b)))]
cat=[[P.id(('degree',a,k))for k in range(LO,HI+1)]for a in range(N)]
h=[[P.id(('high',j,a))for a in range(N)]for j in range(2)]
f=[[[P.id(('f',j,a,k))for k in (1,2)]for a in range(N)]for j in range(2)]
nc=0
def clause(c):
 global nc
 s.add_clause(c);nc+=1
def exact(v,k,guard=None):
 for c in CardEnc.equals(v,bound=k,vpool=P,encoding=EncType.seqcounter).clauses:clause(([-guard]if guard else[])+c)
for a in range(N):
 exact(cat[a],1)
 inc=[edge(a,b)for b in range(N)if a!=b]
 for k,z in enumerate(cat[a]):
  exact(inc,k+LO,z)
  ds=N-1-(k+LO)
  if ds>=7:
   for j in range(2):clause([-z,h[j][a]])
  elif ds==5:
   for j in range(2):clause([-z,-h[j][a]])
  else:
   clause([-z,h[0][a],h[1][a]]);clause([-z,-h[0][a],-h[1][a]])
  for j in range(2):
   for hh in (0,1):
    fv=7-ds+hh
    for t in (1,2):
     clause([-z,(-h[j][a]if hh else h[j][a]),(f[j][a][t-1]if fv>=t else -f[j][a][t-1])])
# each cut from a proper induced component of an 8-critical graph has >=7 edges
for j in range(2):
 for c in CardEnc.atleast([x for a in range(N)for x in f[j][a]],bound=7,vpool=P,encoding=EncType.seqcounter).clauses:clause(c)
# degree order (all D graphs relabel to it)
for a in range(N-1):
 for i in range(4):
  for j in range(i):clause([-cat[a][i],-cat[a+1][j]])
 # for degree6 in S, sort high-A flags within equal-degree group
 k=(N-1-6)-LO
 clause([-cat[a][k],-cat[a+1][k],h[0][a],-h[0][a+1]])
# static low induced C4 and diamond impossible, using every 4-subset / complement matching edge forms
for V in I.combinations(range(N),4):
 es=list(I.combinations(V,2))
 # S diamond means D exactly one edge; S C4 means D matching.
 for zeros in [{e}for e in es]+[{e,g}for e,g in I.combinations(es,2)if not set(e)&set(g)]:
  # D present precisely zeros, forbid this on all-low
  conditions=[-edge(*e)if e in zeros else edge(*e)for e in es]
  for j in range(2):clause(conditions+[h[j][a]for a in V])
# seven-clique forbidden in S
for V in I.combinations(range(N),7):clause([edge(a,b)for a,b in I.combinations(V,2)])
def pop(x):return x.bit_count()
def gallai(G,V):
 for T in nx.biconnected_components(G.subgraph(V)):
  if len(T)<=2:continue
  K=G.subgraph(T);e=K.number_of_edges()
  if e==len(T)*(len(T)-1)//2:continue
  if len(T)%2==1 and all(d==2 for _,d in K.degree()):continue
  return False
 return True
def gallai_cut(G,hh,j):
 V=[a for a in range(N)if not hh[j][a]]
 if gallai(G,V):return False
 for a in V[:]:
  T=[b for b in V if b!=a]
  if not gallai(G,T):V=T
 clause([h[j][a]for a in V]+[edge(a,b)if G.has_edge(a,b)else -edge(a,b)for a,b in I.combinations(V,2)])
 return True
def clique_core_cut(G,hh):
 # induced K7-e, core K5 must high both
 for V in I.combinations(range(N),7):
  if sum(G.has_edge(a,b)for a,b in I.combinations(V,2))!=20:continue
  core=[a for a in V if all(a==b or G.has_edge(a,b)for b in V)]
  for j in range(2):
   for a in core:
    if not hh[j][a]:
     clause([h[j][a]]+[edge(x,y)if G.has_edge(x,y)else -edge(x,y)for x,y in I.combinations(V,2)])
     return True
 return False
def hall_part(adj,w,rng):
 # choose cliques containing least remaining vertex; memoize remaining/slots.
 cl=[[]for _ in range(N)]
 for a in range(N):
  z=adj[a]&~((1<<(a+1))-1)
  for T in range(1<<pop(z)):
   # enumerate actual submasks via simple loop separately below
   break
  sub=z
  while True:
   ok=True
   for b in range(N):
    if sub>>b&1 and (sub&~(1<<b))&~adj[b]:ok=False;break
   if ok:
    m=sub|(1<<a);w0=sum(w[b]for b in range(N)if m>>b&1)
    if w0<=6:cl[a].append((m,w0))
   if not sub:break
   sub=(sub-1)&z
  rng.shuffle(cl[a]);cl[a].sort(key=lambda x:-pop(x[0]))
 memo=set()
 def dfs(left,slots):
  if not left:return []
  if pop(left)>pop(slots)*(1+HI):return None
  key=(left,slots)
  if key in memo:return None
  a=(left&-left).bit_length()-1
  for m,z in cl[a]:
   if m&left!=m:continue
   avail=slots&~((1<<z)-1)
   if not avail:continue
   q=avail&-avail;t=dfs(left^m,slots^q)
   if t is not None:return [(m,q.bit_length()-1)]+t
  memo.add(key);return None
 return dfs((1<<N)-1,127)
cuts=[];seen=set()
def addpart(part,j):
 key=(j,tuple(sorted(part)))
 if key in seen:return False
 seen.add(key);cuts.append(key)
 missing=[];overs=[]
 for m,z in part:
  V=[a for a in range(N)if m>>a&1]
  missing.extend(-edge(a,b)for a,b in I.combinations(V,2))
  if 2*len(V)>z:
   ov=P.id(('over',j,m,z));overs.append(ov)
   # cache per class/slot: repeated clauses harmless but avoid
   if (j,m,z) not in over_seen:
    over_seen.add((j,m,z))
    for c in CardEnc.atleast([x for a in V for x in f[j][a]],bound=z+1,vpool=P,encoding=EncType.seqcounter).clauses:clause([-ov]+c)
 clause(missing+overs)
 return True
over_seen=set();rng=random.Random(404);start=time.monotonic();residual=[];gall=core=0
for step in range(LIMIT):
 if not s.solve():
  print('UNSAT',step,len(cuts),gall,core,'clauses',nc,'time',time.monotonic()-start,flush=True);break
 M={x for x in s.get_model()if x>0}
 adj=[0]*N;G=nx.empty_graph(N);hh=[[int(h[j][a]in M)for a in range(N)]for j in range(2)]
 for (a,b),v in D.items():
  if v in M:adj[a]|=1<<b;adj[b]|=1<<a
  else:G.add_edge(a,b)
 if not nx.is_connected(G):
  V=next(iter(nx.connected_components(G)));clause([-edge(a,b)for a in V for b in range(N)if b not in V]);continue
 if gallai_cut(G,hh,0)or gallai_cut(G,hh,1):gall+=1;continue
 # core test expensive; only if no Hall partition
 w=[[sum(x in M for x in f[j][a])for a in range(N)]for j in range(2)]
 valid=0
 for j in range(2):
  for _ in range(2):
   part=hall_part(adj,w[j],rng)
   if part is None:break
   if not addpart(part,j):break
   valid+=1
 if not valid:
  if clique_core_cut(G,hh):core+=1;continue
  # exact LIST proof not implemented in this pilot: save residual and block same exact D/flag pair.
  code=sum(1<<i for i,(a,b)in enumerate(I.combinations(range(N),2))if adj[a]>>b&1)
  rr=[code,sum(1<<a for a in range(N)if hh[0][a]),sum(1<<a for a in range(N)if hh[1][a])]
  residual.append(rr);print('RES',json.dumps(rr),'step',step,flush=True)
  clause([(-v if v in M else v)for v in list(D.values())+h[0]+h[1]])
 if step%100==0:print('STEP',step,'cuts',len(cuts),'gall',gall,'core',core,'res',len(residual),'clauses',nc,'time',round(time.monotonic()-start,2),flush=True)
else:print('LIMIT',LIMIT,len(cuts),gall,core,len(residual),'clauses',nc,'time',time.monotonic()-start,flush=True)
json.dump(dict(cuts=cuts,residual=residual,gallai=gall,core=core),open(f'terminal{N}_connected_hallcegar_snapshot.json','w'))
