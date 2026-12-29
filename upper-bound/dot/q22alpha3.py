import itertools as I,time,sys,json
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
from pysat.solvers import Solver
N=22
def build(case):
 # h1, h0-z0, h0-z1.
 h,z,B,A = [(1,0,(5,5,5),(2,1,1)),(0,0,(5,5,4),(2,2,1)),(0,1,(5,5,5),(1,1,1))][case]
 typev=[];fixed={}
 for i in range(3):
  for j in range(i+1,3):fixed[i,j]=1
 for i in range(3):
  typev+= [('B',i)]*B[i]
 for i in range(3):
  typev+= [('A',i)]*A[i]
 typev += [('Z',0)]*z
 assert len(typev)==19
 for v,(t,i) in enumerate(typev,3):
  for q in range(3):fixed[q,v]=int((t=='B' and q!=i) or (t=='A' and q==i))
 for a,b in I.combinations(range(3,N),2):
  if typev[a-3][0]=='B' and typev[a-3]==typev[b-3]:fixed[a,b]=0
 var={p:i+1 for i,p in enumerate(p for p in I.combinations(range(N),2) if p not in fixed)}
 V=IDPool(start_from=len(var)+1);cnf=CNF()
 flags=[V.id('low'+str(i)) for i in range(N)] # true means Q degree14
 for i in range(N):
  base=sum(k for p,k in fixed.items() if i in p)
  L=[v for p,v in var.items() if i in p]
  cnf.extend(CardEnc.equals(L+[-flags[i]],bound=14-base,vpool=V,encoding=EncType.seqcounter).clauses)
 if h:
  cnf.append([flags[0]]);cnf.append([-flags[1]]);cnf.append([-flags[2]])
  cnf.extend(CardEnc.atmost(flags,bound=6,vpool=V,encoding=EncType.seqcounter).clauses)
 else:
  for fl in flags:cnf.append([-fl])
 for p in I.combinations(range(N),2):
  if p in fixed:
   if fixed[p]:cnf.append([-flags[p[0]],-flags[p[1]]])
  else:cnf.append([-flags[p[0]],-flags[p[1]],-var[p]])
 def add(U,val):
  C=[]
  for p in I.combinations(U,2):
   if p in fixed:
    if fixed[p]!=val:return
   else:C.append(-var[p] if val else var[p])
  cnf.append(C)
 for U in I.combinations(range(N),4): add(U,1)
 for U in I.combinations(range(N),7): add(U,0)
 return cnf,fixed,var,flags
if __name__=='__main__':
 case=int(sys.argv[1]);t=time.monotonic();cnf,F,V,fl=build(case);print('CNF',case,cnf.nv,len(cnf.clauses),time.monotonic()-t,flush=True)
 if len(sys.argv)>2:cnf.to_file(sys.argv[2])
 with Solver(name='cadical195',bootstrap_with=cnf.clauses) as s:
  print('solve',s.solve(),time.monotonic()-t,flush=True)
  if s.get_model():
   M=set(s.get_model());print(json.dumps({'edges':[p for p,k in F.items() if k]+[p for p,k in V.items() if k in M],'d14':[i for i,x in enumerate(fl) if x in M]}),flush=True)
