# Exact carrier-12 aggregate mask-count enumeration: density and near-saturation geometry.
# Read primary support-bound survivor lines. Every retained count vector is only
# necessary, NOT an F* construction. Python integer arithmetic (no MILP).
from joint_support import support,comps
import sys,json
from collections import Counter
def check(g,n,d):
 h,e,a,m4,m5=support(g);ef=(7*n+d)//2;s0=6*h-e-12-ef+2*n
 assert s0>=0
 masks=m4+m5;k4=len(m4)
 # Precompute all high subsets and their contributions.
 data=[]
 for U in range(1<<h):
  eu=sum((a[i]&U).bit_count() for i in range(h) if U>>i&1)//2
  bound=6*(n+U.bit_count())-12-ef-eu
  coef=tuple((s&U).bit_count() for s in masks)
  data.append((bound,coef))
 edge_data=[]
 for i in range(h):
  for j in range(i+1,h):
   if a[i]>>j&1:
    c=(a[i]&a[j]).bit_count()
    coef=tuple(int(bool(s>>i&1) and bool(s>>j&1)) for s in masks)
    edge_data.append((c,coef))
 tested=degfail=trifail=densityfail=0
 for t in range(min(s0,n-d)+1):
  slack=s0-t
  n4=n-t
  constraints=[]
  for bound,coef in data:
   mx=n4*max(coef[:k4])+t*max(coef[k4:],default=0)
   if mx>bound:constraints.append((bound,coef,mx-bound))
  constraints.sort(key=lambda x:x[2],reverse=True)
  for c5 in comps(t,len(m5)):
   for c4 in comps(n4,k4):
    tested+=1;X=c4+c5
    deg=[a[i].bit_count()+sum(x for x,s in zip(X,masks) if s>>i&1) for i in range(h)]
    if min(deg)<6-slack:degfail+=1;continue
    if slack<=1 and any(c+sum(x*k for x,k in zip(X,coef))<2-slack for c,coef in edge_data):trifail+=1;continue
    if any(sum(x*k for x,k in zip(X,coef))>bound for bound,coef,_ in constraints):densityfail+=1;continue
    return dict(witness=X,slack=slack,m4=m4,m5=m5,tested=tested,degfail=degfail,trifail=trifail,densityfail=densityfail)
 return dict(witness=None,tested=tested,degfail=degfail,trifail=trifail,densityfail=densityfail)
if __name__=='__main__':
 totals=Counter();out={}
 for line in sys.stdin:
  g=line.split()[0]
  for p in line.split('profiles=')[1].strip().strip(',').split(','):
   n,d=map(int,p.split(':'));R=check(g,n,d);out[(g,p)]=R;totals['profiles']+=1
   for k in ['tested','degfail','trifail','densityfail']:totals[k]+=R[k]
   if R['witness'] is not None:totals['survive']+=1;print(g,p,'slack',R['slack'],'maskcounts',R['witness'],flush=True)
 print(dict(totals),file=sys.stderr)
 json.dump([[g,p,R] for (g,p),R in out.items()],open('carrier12_counts.json','w'))
