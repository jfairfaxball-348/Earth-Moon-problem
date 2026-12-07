# Reuse ctypes declarations only, then optional-edge solver.
exec(open('lazy.py').read().split('D=json.load')[0])
import itertools
D=json.load(open('baseline.json'));E=D['edges'];pages=[set(map(tuple,a)) for a in D['pages']];s=[0 if tuple(e) in pages[0] else 1 if tuple(e) in pages[1] else 2 for e in E];M=len(E);A=C.c_int*M;out=A();o=C.CDLL('./oracle.so');o.init(61,M,(C.c_int*(2*M))(*[v for e in E for v in e]));scope=int(sys.argv[1]);budget=int(sys.argv[2]);sec=float(sys.argv[3]);mode=sys.argv[4];
S=set(range(10))|set(range(10+17*scope,27+17*scope));V=[i for i in range(M) if (scope<0 or set(E[i])<=S) and (mode!='fixed' or not set(E[i])<=set(range(10)))];X={(i,p):constant(ctx,sym(ctx,2*i+p),bs) for i in V for p in (0,1)};N={k:not_(ctx,v) for k,v in X.items()};
def clause(l):
 if not l:raise RuntimeError('fixed obstruction')
 assert_(ctx,sol,or_(ctx,len(l),(P*len(l))(*l)))
def card(l,k):
 if k<0:raise RuntimeError('negative cap')
 if k<len(l):assert_(ctx,sol,atmost(ctx,len(l),(P*len(l))(*l),k))
for i in V:clause([N[i,0],N[i,1]])
card(list(N.values()),2*len(V)-sum(s[i]!=2 for i in V)-1)
card([N[i,s[i]] for i in V if s[i]!=2],budget)
for Uset in [set(range(61)),set(range(10)),set(range(44,61))|{0,2,6,8},set(range(10,27))|{1,2,8,9},set(range(27,44))|{3,5,7,9}]:
 L=[i for i in range(M) if set(E[i])<=Uset];cap=3*len(Uset)-6
 for p in [0,1]:card([X[i,p] for i in L if i in V],cap-sum(s[i]==p for i in L if i not in V))
for row in json.load(open('obstructions.json')):
 p=row['page'];K=[E.index(e) for e in row['witness']]
 if all(i in V or s[i]==p for i in K):clause([N[i,p] for i in K if i in V])
start=time.monotonic();nc=0;iterations=0;status='CAP'
while time.monotonic()-start<sec:
 r=check(ctx,sol)
 if r==-1:status='UNSAT';break
 if r!=1:status='UNKNOWN';break
 m=model(ctx,sol);model_inc(ctx,m);q=s[:];y=P()
 for i in V:
  q[i]=2
  for p in [0,1]:
   assert ev(ctx,m,X[i,p],True,C.byref(y))
   if value(ctx,y)==1:q[i]=p
 model_dec(ctx,m);iterations+=1;bad=False
 for p in [0,1]:
  K=list(out[:o.witness(A(*q),p,out)])
  if not K:continue
  bad=True;clause([N[i,p] for i in K if i in V]);nc+=1
 if not bad:
  status='FOUND';json.dump({'n':61,'edges':E,'pages':[[E[i] for i in range(M) if q[i]==p] for p in [0,1]],'missing':[E[i] for i in range(M) if q[i]==2]},open('lns-best-'+str(scope)+mode+'.json','w'));break
print(scope,mode,budget,len(V),iterations,nc,status,flush=True)
