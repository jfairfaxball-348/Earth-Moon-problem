import networkx as nx,itertools as I,json,collections,sys,time
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
N=12
def graph(m):
 g=nx.empty_graph(N);g.add_edges_from((a,b)for i,(a,b)in enumerate(I.combinations(range(N),2))if not(m>>i&1));return g
def can(m,H): 
 g=graph(m)
 for a in g:g.nodes[a]['f']=str(H>>a&1)
 return g
def pairgraph(m,h,k):
 g=graph(m)
 for a in g:g.nodes[a]['f']=str((h>>a&1)+2*(k>>a&1))
 return g
def wh(g):return nx.weisfeiler_lehman_graph_hash(g,node_attr='f')
def iso(a,b):return nx.is_isomorphic(a,b,node_match=lambda u,v:u['f']==v['f'])
def dedup():
 pairs=collections.defaultdict(list);flags=collections.defaultdict(list);pout=[];fout=[]
 lines=[]
 for l in open('terminal12_connected_hall_cegar.log'):
  if l.startswith('RES '):lines.append(tuple(json.loads(l.split(' step')[0][4:])))
 for m,h,k in lines:
  g=pairgraph(m,h,k);g2=pairgraph(m,k,h);q=wh(g);q2=wh(g2)
  if any(iso(g,t)for _,t in pairs[q])or any(iso(g2,t)for _,t in pairs[q2]):continue
  ids=[]
  for j in (h,k):
   a=can(m,j);r=wh(a);oid=next((i for i,t in flags[r]if iso(a,t)),None)
   if oid is None:oid=len(fout);fout.append((m,j));flags[r].append((oid,a))
   ids.append(oid)
  pout.append((m,h,k,*ids));pairs[q].append((len(pout)-1,g))
 return len(lines),pout,fout
def lc(adj,ls):
 C=[-1]*N
 def dfs(left):
  if not left:return tuple(C)
  best=8;v=-1;p=0
  for a in range(N):
   if not(left>>a&1):continue
   q=ls[a]
   for b in range(N):
    if (adj[a]>>b&1)and C[b]>=0:q&=~(1<<C[b])
   k=q.bit_count()
   if k<best:v=a;best=k;p=q
  if not p:return None
  while p:
   q=p&-p;p-=q;C[v]=q.bit_length()-1
   r=dfs(left^(1<<v))
   if r is not None:return r
  C[v]=-1
  return None
 return dfs((1<<N)-1)
def test(arg):
 i,m,H=arg
 G=graph(m);adj=[sum(1<<b for b in G[a])for a in range(N)]
 f=[7-G.degree(a)+(H>>a&1)for a in range(N)]
 P=IDPool(start_from=N*7+1);s=Solver(name='cadical195')
 def b(a,c):return 1+7*a+c
 for a,val in enumerate(f):
  for co in I.combinations(range(7),val+1):s.add_clause([-b(a,c)for c in co])
  for co in I.combinations(range(7),8-val):s.add_clause([b(a,c)for c in co])
 a=max(range(N),key=lambda a:min(f[a],7-f[a]))
 for c in range(7):s.add_clause([b(a,c)if c<f[a]else -b(a,c)])
 partitions=[]
 for j in range(1000):
  s.conf_budget(20000);ans=s.solve_limited()
  if ans is None:return dict(i=i,m=m,H=H,status='LIMIT',partitions=partitions)
  if not ans:return dict(i=i,m=m,H=H,status='REDUCIBLE',partitions=partitions)
  M=set(s.get_model());ls=[sum(1<<c for c in range(7)if b(a,c)not in M)for a in range(N)]
  col=lc(adj,ls)
  if col is None:return dict(i=i,m=m,H=H,status='BAD',lists=ls,partitions=partitions)
  rem={};p=tuple(rem.setdefault(v,len(rem))for v in col)
  if p in partitions:raise RuntimeError('same partition')
  partitions.append(p)
  X=[P.id()for _ in rem];Y=[P.id()for _ in range(7)]
  for co in CardEnc.atleast(X+Y,8,vpool=P,encoding=EncType.seqcounter).clauses:s.add_clause(co)
  for k,x in enumerate(X):
   for c,y in enumerate(Y):s.add_clause([-x,-y]+[b(a,c)for a in range(N)if p[a]==k])
 return dict(i=i,m=m,H=H,status='LIMIT',partitions=partitions)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 n,pairs,flags=dedup();print('labelled',n,'pair_orbits',len(pairs),'flag_orbits',len(flags),flush=True)
 json.dump(dict(pairs=pairs,flags=flags),open('terminal12_residual_orbits.json','w'))
 with ProcessPoolExecutor(max_workers=4)as p:
  for r in p.map(test,[(i,m,h)for i,(m,h)in enumerate(flags)]):print(json.dumps(r,separators=(',',':')),flush=True)
