import ctypes as C,json,sys,time,random,networkx as nx
z=C.CDLL('libz3.so.4'); P=C.c_void_p; U=C.c_uint; I=C.c_int
def f(name,rest,*args):
 q=getattr(z,'Z3_'+name);q.restype=rest;q.argtypes=args;return q
cfg=f('mk_config',P)();ctx=f('mk_context',P,P)(cfg);f('del_config',None,P)(cfg)
mk_solver=f('mk_solver',P,P);sol=mk_solver(ctx);f('solver_inc_ref',None,P,P)(ctx,sol)
assert_=f('solver_assert',None,P,P,P);check=f('solver_check',I,P,P);model=f('solver_get_model',P,P,P)
model_inc=f('model_inc_ref',None,P,P);model_dec=f('model_dec_ref',None,P,P);ev=f('model_eval',C.c_bool,P,P,P,C.c_bool,C.POINTER(P));value=f('get_bool_value',I,P,P)
bs=f('mk_bool_sort',P,P)(ctx);sym=f('mk_int_symbol',P,P,I);constant=f('mk_const',P,P,P,P);not_=f('mk_not',P,P,P);or_=f('mk_or',P,P,U,C.POINTER(P));atmost=f('mk_atmost',P,P,U,C.POINTER(P),U);params=f('mk_params',P,P)(ctx);f('params_inc_ref',None,P,P)(ctx,params);f('params_set_uint',None,P,P,P,U)(ctx,params,f('mk_string_symbol',P,P,C.c_char_p)(ctx,b'timeout'),3000);f('solver_set_params',None,P,P,P)(ctx,sol,params)
D=json.load(open('baseline.json'));E=D['edges'];pages=[set(map(tuple,a)) for a in D['pages']];s=[0 if tuple(e) in pages[0] else 1 if tuple(e) in pages[1] else 2 for e in E];M=len(E);A=C.c_int*M;out=A();o=C.CDLL('./oracle.so');o.init(61,M,(C.c_int*(2*M))(*[v for e in E for v in e]));idx=int(sys.argv[1]);goal=E.index(D['missing'][idx]) if idx>=0 else -1;budget=int(sys.argv[2]);scope=sys.argv[3];sec=float(sys.argv[4]);active=[i for i in range(M) if idx<0 or s[i]!=2 or i==goal];
private=next((v for v in E[goal] if v>=10),None) if idx>=0 else None;S=set(range(10))| (set(range(10+17*((private-10)//17),27+17*((private-10)//17))) if private is not None else set());V=[i for i in active if scope=='all' or set(E[i])<=S];assert idx<0 or goal in V
X={i:constant(ctx,sym(ctx,i),bs) for i in V};N={i:not_(ctx,v) for i,v in X.items()}
def clause(l):
 if not l:raise RuntimeError('fixed obstruction')
 assert_(ctx,sol,or_(ctx,len(l),(P*len(l))(*l)))
def card(l,k):
 if k<0: raise RuntimeError('infeasible cap')
 if k<len(l):assert_(ctx,sol,atmost(ctx,len(l),(P*len(l))(*l),k))
card([X[i] if s[i]==0 else N[i] for i in V if s[i]!=2],budget)
for Uset in [set(range(61)),set(range(10)),set(range(44,61))|{0,2,6,8},set(range(10,27))|{1,2,8,9},set(range(27,44))|{3,5,7,9}]:
 L=[i for i in active if set(E[i])<=Uset]; cap=3*len(Uset)-6
 for p in [0,1]:card([X[i] if p==1 else N[i] for i in L if i in X],cap-sum(s[i]==p for i in L if i not in X))
# Encode all-length path separation using auxiliary vertex-side variables.
import itertools
G=nx.Graph();G.add_nodes_from(range(61));G.add_edges_from(E[i] for i in active);EI={tuple(e):i for i,e in enumerate(E)};counter=M+1
cliques=[tuple(sorted(c)) for c in nx.find_cliques(G) if len(c)==8];covered=[];almost=[]
for a,b in nx.non_edges(G):
 for c in cliques:
  if a not in c and b not in c and set(c)<=set(G[a])|set(G[b]):covered.append((a,b,c))
 for c in nx.find_cliques(G.subgraph(set(G[a])&set(G[b]))):
  for Q in itertools.combinations(sorted(c),7):almost.append((a,b,Q))
def fresh():
 global counter
 v=constant(ctx,sym(ctx,counter),bs);counter+=1;return v
def separate(a,b,Q,p,guard=None):
 Y={v:fresh() for v in G if v not in Q};guardlit=[] if guard is None else [not_(ctx,guard)]
 clause(guardlit+[Y[a]]);clause(guardlit+[not_(ctx,Y[b])])
 for i in active:
  u,v=E[i]
  if u not in Y or v not in Y:continue
  if i not in X and s[i]!=p:continue
  L=guardlit+([X[i] if p==0 else N[i]] if i in X else [])
  clause(L+[not_(ctx,Y[u]),Y[v]]);clause(L+[Y[u],not_(ctx,Y[v])])
for a,b,Q in almost:
 for p in (0,1):separate(a,b,Q,p)
for a,b,Q in covered:
 g=fresh();separate(a,b,Q,0,g);separate(a,b,Q,1,not_(ctx,g))
print('separation',idx,len(almost),len(covered),counter-M-1,flush=True)
start=time.monotonic();nc=0;iterations=0;status='CAP'
while time.monotonic()-start<sec:
 r=check(ctx,sol)
 if r==-1:status='UNSAT';break
 if r!=1:status='UNKNOWN';break
 m=model(ctx,sol);model_inc(ctx,m);q=s[:];y=P()
 for i,v in X.items():assert ev(ctx,m,v,True,C.byref(y));q[i]=int(value(ctx,y)==1)
 model_dec(ctx,m);iterations+=1;bad=False
 for p in [0,1]:
  K=list(out[:o.witness(A(*q),p,out)])
  if not K:continue
  bad=True;clause([X[i] if p==0 else N[i] for i in K if i in X]);nc+=1
 if not bad:
  status='FOUND';json.dump({'n':61,'edges':E,'pages':[[E[i] for i in active if q[i]==p] for p in [0,1]],'missing':[E[i] for i in range(M) if q[i]==2]},open('lazy-best-'+str(idx)+'.json','w'));break
print(idx,E[goal] if idx>=0 else 'FULL',scope,budget,len(V),iterations,nc,status,flush=True)
