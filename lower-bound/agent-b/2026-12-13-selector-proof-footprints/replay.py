"""Independently verify rooted selection and hereditary span screens."""
from itertools import combinations,product
from pathlib import Path
from collections import Counter
from rotcheck import e,planar_rotation
import base64,gzip,json
P=Path(__file__).parent
D=json.loads(gzip.decompress(base64.b64decode((P/'cert.b64').read_bytes())))
def edges(d):
 Q=[set(map(tuple,p))for p in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(d['n'],p,r)
 return set.union(*Q)
def has9(n,E):
 A={u:set()for u in range(n)}
 for u,v in E:A[u].add(v);A[v].add(u)
 order=sorted(A,key=lambda x:(len(A[x]),x),reverse=True);best=[]
 def clique(S,U):
  if len(S)>len(best):best[:]=S
  if len(best)>=9:return
  while U and len(S)+len(U)>len(best):
   u=U.pop(0);clique(S+[u],[v for v in U if v in A[u]])
   if len(best)>=9:return
 clique([],order);C=dict(zip(best,range(len(best))))
 def visit():
  if len(C)==n:return True
  W={u:set(range(9))-{C[v]for v in A[u]if v in C}for u in A if u not in C}
  v=min(W,key=lambda v:(len(W[v]),-len(A[v])))
  for c in sorted(W[v]):
   C[v]=c
   if visit():return True
   del C[v]
  return False
 return visit()
def word(w,n,E,L,result):
 assert len(w)==n and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in E)
 assert [i for i,(u,v)in enumerate(L)if w[u]==w[v]]==[result]
S=[];proves=[]
for i,d in enumerate(D['sources']):
 n=d['n'];E=edges(d);L=list(map(tuple,d['flags']))
 a=next(iter(set.intersection(*map(set,L))))
 tips=[next(u for u in f if u!=a)for f in L]
 assert not E&set(L) and all(e(u,v)in E for u,v in combinations(tips,2))
 for k,w in d['words'].items():word(w,n,E,L,int(k))
 assert set(d['words'])=={'0','1','2'}
 F=[]
 for q in D['proofs'][i]:
  V=q['vertices'];W={u:j for j,u in enumerate(V)};assert set(tips+[a])<=set(V)
  E0=set(map(tuple,q['edges']));assert E0<=E
  L0={e(W[u],W[v])for u,v in L};F0={e(W[u],W[v])for u,v in E0}
  assert not has9(len(V),F0|L0)
  F.append(E0)
 assert F
 print('Native selector',n,len(E),'all three choices; proof supports',[(len({u for p in f for u in p}),len(f))for f in F])
 proves.append(F);S.append((a,tips,E,n))
C=Counter()
for d in D['targets']:
 F=set(map(tuple,d['edges']));a=d['root'];U,V=map(set,d['flags']);J={int(u):v for u,v in d['map'].items()}
 cross={e(u,v)for u,v in product(U,V)}
 A=[];B=[]
 for (r,T,E,n),f in zip(S,proves):
  if r==a and set(T)==U and E<=F:A.extend(f)
  if r not in J or not set(T)<=J.keys()or not {u for p in E for u in p}<=J.keys()or J[r]!=a or {J[u]for u in T}!=V:continue
  if {e(J[u],J[v])for u,v in E}<=F:B.extend({e(J[u],J[v])for u,v in q}for q in f)
 best=None
 for p,q in product(A,B):
  E=p|q|cross
  assert E<=F
  n=len({u for x in E for u in x});sl=6*n-12-len(E)
  if best is None or sl<best[0]:best=sl,n,len(E)
 C['not matched to proof' if best is None else 'hereditary excess' if best[0]<0 else 'passes this screen']+=1
 if best and best[0]<0:print('Target shell',d['n'],len(F),'contains impossible support',best[1:], 'slack',best[0])
print('Scope of audited rooted shells',dict(C))
