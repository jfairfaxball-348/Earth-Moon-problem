"""Independent replay of lower bounds on arbitrary critical-bank orders."""
import collections,gzip,itertools as I,json,math
from fractions import Fraction
from pathlib import Path

def binomial(k):return math.comb(k,2)
def alpha(k):return Fraction((k+1)*(k-2),2*(k-1))
def bank_min(k,d):
 if not d:return binomial(k)
 if k==3:return 3+d
 if d==2:return binomial(k)+2*k-4
 return math.ceil(binomial(k)+alpha(k)*d)

def replay(W,Q):
 L=len(W);Q={tuple(sorted(z)) for z in Q}
 wcost=[sum(W[j] if i==k else W[k] if i==j else 0 for j,k in Q) for i in range(L)]
 slopes=[None if k<=2 else alpha(k)+wcost[i]-6 for i,k in enumerate(W)]
 if any(x is not None and x<=0 for x in slopes):return None
 slack=6*sum(W)-12-sum(map(binomial,W))-sum(W[i]*W[j] for i,j in Q);assert slack>=0
 caps=[int(slack/x) if x is not None else 0 for x in slopes]
 maybe=[]
 def go(i,P,l):
  if i==L:maybe.append(P);return
  k=W[i]
  for d in range(caps[i]+1):
   if d==1 or k==3 and d%2:continue
   write=bank_min(k,d)-binomial(k)+d*(wcost[i]-6)+d*sum(P[j] for j in range(i) if (j,i) in Q)
   if write<=l:go(i+1,P+(d,),l-write)
 go(0,(),slack)
 R=set()
 for P in maybe:
  Z=[w+d for w,d in zip(W,P)];costs=[bank_min(w,d) for w,d in zip(W,P)];good=True
  for s in range(1,L+1):
   if not good:break
   for V in I.combinations(range(L),s):
    n=sum(Z[i] for i in V)
    if n<3:continue
    E={e for e in I.combinations(V,2) if e in Q};cross=sum(Z[i]*Z[j] for i,j in E)
    if cross+sum(costs[i] for i in V)>6*n-12:
     good=False;break
    if cross>4*n-8 and not any(all(e in E for e in I.combinations(T,2)) for T in I.combinations(V,3)):
     good=False;break
  if good:R.add(P)
 return R

def main():
 p=Path(__file__).with_name('evidence.json.gz')
 with gzip.open(p,'rt') as f:doc=json.load(f)
 O=doc['profiles'];C=collections.Counter();family=collections.defaultdict(collections.Counter)
 assert len({r['source'] for r in doc['parents']})==642
 for r in doc['parents']:
  name=r['source'];A=replay(r['weights'],r['quotient'])
  c=family[name.split('/')[0]]
  for s in C,c:s['parents']+=1
  if A is None:
   assert name not in O
   for s in C,c:s['nonpositive_rates']+=1
   continue
  if not A:
   for s in C,c:s['all_orders_excluded']+=1
  elif not any(any(z) for z in A):
   for s in C,c:s['no_nontrivial_order']+=1
  else:
   for s in C,c:s['has_nontrivial_orders']+=1
  B={tuple(z) for z in O.get(name,())}
  assert B=={q for q in A if any(q)},name
  for s in C,c:s['nontrivial_profiles']+=len(B)
  if name=='five-rim-single-thread/abstract-044.json':assert A=={(0,)*8}
 assert all(doc['counts'][k]==v for k,v in C.items())
 print(dict(C))
 for k,v in sorted(family.items()):print(k,dict(v))
if __name__=='__main__':main()
