import ctypes as C,json,sys,time,random,networkx as nx
z=C.CDLL('libz3.so.4'); P=C.c_void_p; U=C.c_uint; I=C.c_int
def f(name,rest,*args):
 q=getattr(z,'Z3_'+name);q.restype=rest;q.argtypes=args;return q
cfg=f('mk_config',P)();ctx=f('mk_context',P,P)(cfg);f('del_config',None,P)(cfg)
tactic=f('mk_tactic',P,P,C.c_char_p)(ctx,b'sat');sol=f('mk_solver_from_tactic',P,P,P)(ctx,tactic);f('solver_inc_ref',None,P,P)(ctx,sol)
assert_=f('solver_assert',None,P,P,P);check=f('solver_check',I,P,P);model=f('solver_get_model',P,P,P)
model_inc=f('model_inc_ref',None,P,P);model_dec=f('model_dec_ref',None,P,P);ev=f('model_eval',C.c_bool,P,P,P,C.c_bool,C.POINTER(P));value=f('get_bool_value',I,P,P)
bs=f('mk_bool_sort',P,P)(ctx);sym=f('mk_int_symbol',P,P,I);constant=f('mk_const',P,P,P,P);not_=f('mk_not',P,P,P);or_=f('mk_or',P,P,U,C.POINTER(P));atmost=f('mk_atmost',P,P,U,C.POINTER(P),U);params=f('mk_params',P,P)(ctx);f('params_inc_ref',None,P,P)(ctx,params);f('params_set_uint',None,P,P,P,U)(ctx,params,f('mk_string_symbol',P,P,C.c_char_p)(ctx,b'timeout'),2000);f('solver_set_params',None,P,P,P)(ctx,sol,params)
D=json.load(open('baseline.json'));E=D['edges'];pages=[set(map(tuple,a)) for a in D['pages']];s=[0 if tuple(e) in pages[0] else 1 if tuple(e) in pages[1] else 2 for e in E];M=len(E);A=C.c_int*M;out=A();o=C.CDLL('./oracle.so');o.init(61,M,(C.c_int*(2*M))(*[v for e in E for v in e]));idx=int(sys.argv[1]);goal=E.index(D['missing'][idx]);budget=int(sys.argv[2]);scope=sys.argv[3];sec=float(sys.argv[4]);active=[i for i in range(M) if s[i]!=2 or i==goal];
private=next((v for v in E[goal] if v>=10),None);S=set(range(10))| (set(range(10+17*((private-10)//17),27+17*((private-10)//17))) if private is not None else set());V=[i for i in active if scope=='all' or set(E[i])<=S];assert goal in V
X={i:constant(ctx,sym(ctx,i),bs) for i in V};N={i:not_(ctx,v) for i,v in X.items()}
def clause(l):
 if not l:raise RuntimeError('fixed obstruction')
 assert_(ctx,sol,or_(ctx,len(l),(P*len(l))(*l)))
def card(l,k):
 if k<0: raise RuntimeError('infeasible cap')
 if k<len(l):assert_(ctx,sol,atmost(ctx,len(l),(P*len(l))(*l),k))
card([X[i] if s[i]==0 else N[i] for i in V if i!=goal],budget)
for Uset in [set(range(61)),set(range(10)),set(range(44,61))|{0,2,6,8},set(range(10,27))|{1,2,8,9},set(range(27,44))|{3,5,7,9}]:
 L=[i for i in active if set(E[i])<=Uset]; cap=3*len(Uset)-6
 for p in [0,1]:card([X[i] if p==1 else N[i] for i in L if i in X],cap-sum(s[i]==p for i in L if i not in X))
# Add literal small obstructions and exterior path cuts in the active graph.
import itertools
G=nx.Graph();G.add_nodes_from(range(61));G.add_edges_from(E[i] for i in active);EI={tuple(e):i for i,e in enumerate(E)}
static=set()
def static_cut(K):
 K=tuple(sorted(K))
 if K in static:return
 static.add(K)
 for p in (0,1):
  if any(i not in X and s[i]!=p for i in K):continue
  clause([X[i] if p==0 else N[i] for i in K if i in X])
def ei(a,b):return EI[tuple(sorted((a,b)))]
for Cq in nx.find_cliques(G):
 if len(Cq)>=5:
  for T in itertools.combinations(Cq,5):static_cut([ei(a,b) for a,b in itertools.combinations(T,2)])
for a,b,c in itertools.combinations(G,3):
 common=set(G[a])&set(G[b])&set(G[c])
 for T in itertools.combinations(sorted(common),3):
  if (a,b,c)>T:continue
  static_cut([ei(u,v) for u in (a,b,c) for v in T])
path_count=0
for a,b in nx.non_edges(G):
 Cmn=set(G[a])&set(G[b])
 if len(Cmn)<7:continue
 for cl in nx.find_cliques(G.subgraph(Cmn)):
  for Cq in itertools.combinations(cl,7):
   J=G.subgraph(set(G)-set(Cq))
   for path in nx.all_simple_paths(J,a,b,cutoff=5):
    static_cut([ei(u,v) for u,v in zip(path,path[1:])]);path_count+=1
print('static',idx,len(static),path_count,flush=True)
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
print(idx,E[goal],scope,budget,len(V),iterations,nc,status,flush=True)
