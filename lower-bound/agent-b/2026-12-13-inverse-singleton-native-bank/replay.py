"""Verify an actual native bank with at most one all-different input arm."""
from itertools import combinations,product
from pathlib import Path
import base64,gzip,json
from rotcheck import e,planar_rotation
P=Path(__file__).parent
def geom(d):
 Q=[set(map(tuple,p))for p in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(d['n'],p,r)
 return Q
def proper(F,w,n):assert len(w)==n and all(0<=p<9 for p in w)and all(w[u]!=w[v]for u,v in F)
def mask(w,L):return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(L))
def rank_gt_7(V,F):
 C=next(z for k in range(7,-1,-1)for z in combinations(sorted(V),k)if set(combinations(z,2))<=F)
 N={u:{v for v in V if e(u,v)in F}for u in V}
 D=dict(zip(C,range(len(C))))
 def extend(U):
  if not U:return True
  options=lambda u:set(range(7))-{D[v]for v in N[u]&D.keys()}
  x=min(U,key=lambda u:(len(options(u)),-len(N[u]&U),u))
  for c in options(x):
   D[x]=c
   if extend(U-{x}):return True
   del D[x]
  return False
 assert not extend(V-set(C))
def main():
 A=json.loads(gzip.decompress(base64.b64decode((P/'cert.b64').read_bytes())))
 d,B,J,W=A['bank'],A['base'],A['tile'],A['words']
 E=geom(d);G=geom(B);Q=geom(J);B0=set.union(*G);J0=set.union(*Q)
 assert B['n']==16 and len(B0)==60 and J['n']==10 and len(J0)==42
 n0=B['old']['n'];U=set(range(n0));H={f for f in B0 if set(f)<=U};G0=list(map(tuple,B['flags']))
 assert B0==H|{e(x,u)for h,x in G0 for u in U-{h}if e(h,u)not in H}
 assert [x for h,x in G0]==list(range(n0,16)) and len({h for h,x in G0})==5
 for (u,x),(v,y)in combinations(G0,2):rank_gt_7(U-{u,v},H)
 assert J0==set(combinations(range(10),2))-{tuple(p)for p in J['flags']}
 assert J['flags'][2]==[8,9]
 assert all(t not in g for t,h in ((8,1),(9,0))for g in Q[h])
 L=[];seen=set(range(16));S=[p.copy()for p in G]
 for j,M in enumerate(d['maps']):
  assert set(M)&seen==set(G0[j])==set(M[8:10])and len(M)==len(set(M))==10
  seen.update(M)
  for h,p in enumerate(Q):S[h].update(e(M[u],M[v])for u,v in p)
  L.extend(e(M[u],M[v])for u,v in J['flags'][:2])
 assert S==E and L==list(map(tuple,d['flags']))and seen==set(range(d['n']))
 F=set.union(*E);assert d['n']==56 and len(F)==270
 total=0
 for a in product(range(4),repeat=5):
  b=sum((x==0)<<i for i,x in enumerate(a))
  if b.bit_count()>1:continue
  word=B['modes'][str(b)].copy();proper(B0,word,16);assert mask(word,G0)==b
  for x,M in zip(a,d['maps']):
   u=W[str(4 if x==0 else x)];proper(J0,u,10);assert mask(u,J['flags'])==(4 if x==0 else x)
   K={u[t]:word[M[t]]for t in (8,9)}
   assert len(K)==len(set(K.values()))and all(K[u[t]]==word[M[t]]for t in (8,9))
   K.update(zip([c for c in range(9)if c not in K],[c for c in range(9)if c not in K.values()]))
   for i,t in enumerate(M[:8]):assert t==len(word);word.append(K[u[i]])
  proper(F,word,56);assert mask(word,L)==sum(x<<(2*i)for i,x in enumerate(a));total+=1
 assert total==648
 # Two all-different arms force two reserve matches via the missing-pair
 # clique rule. Each matched reader makes a singleton old colour, so
 # removing the two old holes would leave a 7-word, forbidden above.
 print('Native inverse singleton bank: 56 vertices, 270 edges; 648 exact nine-colour masks.')
if __name__=='__main__':main()
