"""Finite order bounds for chromatic-preserving complete-join substitutions."""
import argparse,collections,itertools as I,json,math
from fractions import Fraction
from pathlib import Path

def rate(k):
 if k<=2:return Fraction(0)
 return Fraction(k,2)-Fraction(1,k-1)
def lower(k,v,gallai=True):
 if k==1:return 0
 if k==2:return 1
 a=math.ceil(Fraction(k*(k-1),2)+rate(k)*(v-k))
 if gallai and k>=4 and k+2<=v<=2*k-1:
    a=max(a,v*(v-1)//2-(v-k)**2-1)
 return a
def edges(w,Q):
 N=[[] for _ in w]
 for u,v in Q:N[u].append(v);N[v].append(u)
 return N

def catalogue(w,Q):
 n0=sum(w);e0=sum(k*(k-1)//2 for k in w)+sum(w[u]*w[v] for u,v in Q)
 slack=6*n0-12-e0
 N=edges(w,Q);slope=[sum(w[j] for j in N[i])+rate(k)-6 for i,k in enumerate(w)]
 lengths=[]
 for k,s in zip(w,slope):
    if k<=2:lengths.append([k]);continue
    assert s>0
    z=int(slack/s) if slack>=0 else 0
    lengths.append([k]+[v for v in range(k+2,k+z+1) if k!=3 or (v%2)==1])
 check=[]
 for B in range(1,1<<len(w)):
    A=[i for i in range(len(w)) if B>>i&1]
    if sum(w[i] for i in A)<3:continue
    F=[(u,v) for u,v in Q if (B>>u&1) and (B>>v&1)]
    check.append((A,F))
 R=[];C=collections.Counter()
 for v in I.product(*lengths):
    c=[lower(k,x) for k,x in zip(w,v)];n=sum(v);m=sum(c)+sum(v[u]*v[z] for u,z in Q)
    if m>6*n-12:C['full_Euler']+=1;continue
    if any(sum(c[i] for i in A)+sum(v[i]*v[j] for i,j in F)>6*sum(v[i] for i in A)-12 for A,F in check):
       C['hereditary_Euler']+=1
       continue
    R.append(v);C['surviving_orders']+=1
 return dict(input_slack=slack,upper_orders=[max(V) for V in zip(*R)],rate=[str(x) for x in slope],possible=R,counts=C)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('roots',nargs='+',type=Path);a=p.parse_args()
 for f in a.roots:
    V=json.loads(f.read_text());R=catalogue(V['banks'],V['quotient'])
    print(f.name,json.dumps(R,sort_keys=True))
