import json,sys
from itertools import combinations
from pysat.solvers import Glucose4
from pysat.card import CardEnc
import networkx as nx
from importlib.machinery import SourceFileLoader
replay=SourceFileLoader('soft_replay','replay-soft-constructions.py').load_module()
D=replay.generate(json.load(open('soft-face-obstruction-7.json')));U=json.load(open('interface-split.json'))
q='--pin-interface' in sys.argv;n=D['n'];E=set(map(tuple,D['edges']));Z={a:i+1 for i,a in enumerate(sorted(E))};top=len(Z);C=[]
def card(L,d,sgn):
 global top
 A=(CardEnc.atmost if sgn==0 else CardEnc.atleast)(L,d,top_id=top);C.extend(A.clauses);top=max(top,A.nv)
def e(u,v):return tuple(sorted((u,v)))
T=[(a,tuple(combinations(a,2)))for a in combinations(range(n),3)if set(combinations(a,2))<=E]
byv=[[]for _ in range(n)]
for i,(a,p)in enumerate(T):
 for x in a:byv[x].append((i,next(t for t in p if x not in t)))
Y={}
for j in (0,1):
 sg=1-2*j
 card([x*sg for x in Z.values()],3*n-6,0)
 for v in range(n):card([x*sg for a,x in Z.items()if v in a],3,1)
 A={f:[]for f in E}
 for k,(t,p)in enumerate(T):
  top+=1;Y[j,k]=top
  for f in p:C.append([-top,Z[f]*sg]);A[f].append(top)
 for f,V in A.items():
  card(V,2,0)
  for a in V:C.append([-Z[f]*sg]+[x for x in V if x!=a])
 if q:
  def lab(v):return v if v<3 else 3+7*((v-3)//3)+(v-3)%3
  C += [[Z[e(lab(a),lab(b))]*sg] for a,b in U['pages'][j]]
if not q:C.append([Z[(0,1)]])
print('model pinned',q,'clauses',len(C),'triangles',len(T),'variables',top,flush=True)
with Glucose4(bootstrap_with=C,with_proof=True)as s:
 for i in range(1800):
  if not s.solve():
   print('UNSAT',q,i,flush=True)
   assert i==0, 'later results need replay of additional clauses'
   open('full-soft-52.cnf','w').write(f'p cnf {top} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in C))
   open('full-soft-52.drat','w').write('\n'.join(s.get_proof())+'\n')
   break
  M=set(s.get_model());P=[set(),set()]
  for a,x in Z.items():P[int(x not in M)].add(a)
  cuts=0;GG=[]
  for j,p in enumerate(P):
   G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(p);GG.append(G)
   W=list(nx.connected_components(G))
   if len(W)>1:
    s.add_clause([x*(1-2*j)for (u,v),x in Z.items()if (u in W[0])!=(v in W[0])]);cuts+=1
   for v in range(n):
    H=nx.Graph();H.add_nodes_from(G[v]);H.add_edges_from(a for t,a in byv[v]if Y[j,t]in M)
    W=list(nx.connected_components(H))
    if len(W)<=1:continue
    U0=W[0];u=min(U0);w=min(set(H)-U0)
    c=[Z[e(v,x)]*(2*j-1)for x in (u,w)]
    c += [Y[j,t]for t,(a,b)in byv[v]if (a in U0)!=(b in U0)]
    s.add_clause(c);cuts+=1
  if not cuts:
   R=[nx.check_planarity(g)for g in GG];assert all(ok for ok,_ in R)
   D['pages']=[sorted(p)for p in P];D['rot']=[[list(r.neighbors_cw_order(v))for v in range(n)]for ok,r in R];D['status']='PENDING'
   json.dump(D,open('full-soft-52-split.json','w'),separators=(',',':'));print('SPLIT FOUND',q,i,flush=True);break
  if i%100==99:print('steps',i+1,flush=True)
 else:print('capped')
