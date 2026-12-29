# Exploratory aggregate triangle/layer feasibility filter.
# Requires scipy.optimize.milp. Python standard-library graph functions from joint_support.py.
# A feasible aggregate is not a graph or layer embedding; infeasible status alone is not a proof.
import itertools as it
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix
from joint_support import support
from collections import Counter, defaultdict
PROFILES=[('HCdcrHd',15,7),('HCdcrHd',15,9),('I?aKZ`p[W',17,9),('I?ouPjILO',17,9),('ICOcaOc~w',17,9),('ICOcaQuZW',17,9),('ICOccdkZG',17,9),('ICOccdkZG',17,11),('ICQRChiYg',17,9)]
def model(g,n,d,seconds=15):
 h,eh,a,ms,m5=support(g);assert not m5
 m=len(ms);K=h+m;N=h+n;ef=(7*n+d)//2
 s=6*h-eh-12-ef+2*n;assert s in [0,1]
 names=[];ub=[];rows=[];lo=[];hi=[]
 def var(key,u=np.inf):
  names.append(key);ub.append(u);return len(names)-1
 def con(terms,L=-np.inf,U=np.inf):
  r=defaultdict(int)
  for v,c in terms:r[v]+=c
  rows.append({v:c for v,c in r.items() if c});lo.append(L);hi.append(U)
 def eq(t,b):con(t,b,b)
 ns=[var(('n',i),n) for i in range(m)]
 ds=[var(('d8',i),d) for i in range(m)]
 eq([(v,1) for v in ns],n);eq([(v,1) for v in ds],d)
 # One-hot counts yield exact within-type binomial bounds.
 ys=[[var(('count',i,k),1) for k in range(n+1)] for i in range(m)]
 for i in range(m):
  eq([(y,1) for y in ys[i]],1)
  eq([(ns[i],1)]+[(y,-k) for k,y in enumerate(ys[i])],0)
  con([(ds[i],1),(ns[i],-1)],U=0)
 def allowed(i,j):
  if i<h and j<h:return i!=j and bool(a[i]>>j&1)
  if i<h:return bool(ms[j-h]>>i&1)
  return True
 pairs=[(i,j) for i in range(K) for j in range(i,K) if allowed(i,j)]
 E={(l,i,j):var(('edge',l,i,j),1 if j<h else ef+4*n) for l in range(2) for i,j in pairs}
 for i,j in pairs:
  term=[(E[l,i,j],1) for l in range(2)]
  if j<h:eq(term,1)
  elif i<h:eq(term+[(ns[j-h],-1)],0)
  elif i==j:
   con(term+[(y,-k*(k-1)//2) for k,y in enumerate(ys[i-h])],U=0)
  else:
   # Relax exact product bound (a valid upper bound by n-1 times smaller group).
   for q in [i-h,j-h]:con(term+[(ns[q],-(n-1))],U=0)
 def deg_terms(l,i):
  return [(E[l,j,k],int(j==i)+int(k==i)) for j,k in pairs if i in (j,k)]
 for i in range(m):
  v=h+i
  eq(deg_terms(0,v)+deg_terms(1,v)+[(ns[i],-11),(ds[i],-1)],0)
 for l in range(2):
  eq([(E[l,i,j],1) for i,j in pairs],3*N-6-(s if l==1 else 0))
  for i in range(K):
   # Near-maximal layer can have degree 2, but not 1; in saturated min 3.
   k=3-(s if l==1 else 0)
   if i<h:con(deg_terms(l,i),L=k)
   else:con(deg_terms(l,i)+[(ns[i-h],-k)],L=0)
 # Each triangular face contributes its three type-pair edges.
 incidence=defaultdict(list)
 T={}
 for tri in it.combinations_with_replacement(range(K),3):
  ep=Counter(tuple(sorted(p)) for p in it.combinations(tri,2))
  if not all(p in pairs for p in ep):continue
  i,j,k=tri
  for l in range(2):
   t=var(('tri',l,*tri),1 if k<h else 2*ef+8*n);T[l,tri]=t
   for (p,q),mult in ep.items():incidence[l,p,q].append((t,mult))
   # each possible HHH triple occurs at most once per layer, also needs every edge
   if k<h:
    for p,q in ep:con([(t,1),(E[l,p,q],-1)],U=0)
   elif j<h:
    con([(t,1),(ns[k-h],-1)],U=0) # each individual triangle unique
    # HHL triangles use the indicated two high-low edges in this layer
    for p,q in ep:
     if q>=h:con([(t,1),(E[l,p,q],-1)],U=0)
   elif i<h:
    con([(t,1),(E[l,j,k],-1)],U=0)
  if k<h:con([(T[l,tri],1) for l in range(2)],U=1)
  elif j<h:con([(T[l,tri],1) for l in range(2)]+[(ns[k-h],-1)],U=0)
  elif i<h:con([(T[l,tri],1) for l in range(2)]+[(E[l,j,k],-1) for l in range(2)],U=0)
 deficits=[]
 for l in range(2):
  for i,j in pairs:
   terms=incidence[l,i,j]+[(E[l,i,j],-2)]
   if l==1 and s:
    v=var(('quadrilateral_incidence',i,j),4);deficits.append(v);terms.append((v,1))
   eq(terms,0)
 if s:eq([(v,1) for v in deficits],4)
 # All-subset biplanar density, low groups taken whole. For N(U)<3 the
 # bound 6N-12 fails; omit all cases with fewer than 3 known high vertices
 # unless enough low vertices enforced. For >=3 highs always valid.
 for high in range(1<<h):
  hc=high.bit_count()
  if hc<3:continue
  for low in range(1<<m):
   S=high|(low<<h)
   terms=[(E[l,i,j],1) for i,j in pairs if S>>i&1 and S>>j&1 for l in range(2)]
   terms += [(ns[i],-6) for i in range(m) if low>>i&1]
   con(terms,U=6*hc-12)
 # F critical >=7 edge connectivity for a nonempty proper type subset.
 # Let z mark whether a type subset has >=1 low vertex; y counts can express
 # at least 7 crossing when both sides nonempty. For each singleton type
 # enforce if any vertices and not entire F (other unions omitted safely).
 for i in range(m):
  cross=[(E[l,min(h+i,h+j),max(h+i,h+j)],1) for j in range(m) if j!=i for l in range(2)]
  con(cross+[(ys[i][0],7),(ys[i][n],7)],L=7)
 rr=[];cc=[];vv=[]
 for rid,r in enumerate(rows):
  for v,c in r.items():rr.append(rid);cc.append(v);vv.append(c)
 A=coo_matrix((vv,(rr,cc)),shape=(len(rows),len(names))).tocsc()
 R=milp(np.zeros(len(names)),integrality=np.ones(len(names)),bounds=Bounds(np.zeros(len(names)),np.array(ub)),constraints=LinearConstraint(A,np.array(lo),np.array(hi)),options={'time_limit':seconds})
 print(g,n,d,'slack',s,'vars',len(names),'rows',len(rows),'status',R.status,R.message,flush=True)
 if R.x is not None:
  x=np.rint(R.x).astype(int); Ax=A@x
  assert np.all(x>=0) and np.all(x<=np.array(ub)) and np.all(Ax>=np.array(lo)) and np.all(Ax<=np.array(hi))
  print(' VERIFIED aggregate counts',[(ms[i],int(x[ns[i]]),int(x[ds[i]])) for i in range(m)],flush=True)
  return {str(k):int(v) for k,v in zip(names,x) if v}
 return None
if __name__=='__main__':
 import json,sys
 result={}
 for p in PROFILES:
  result[str(p)]=model(*p,seconds=int(sys.argv[1]) if len(sys.argv)>1 else 15)
 with open('triangle_aggregate_witnesses.json','w') as f:json.dump(result,f,indent=2)
