"""Literal A/B colour-language seam and exact single-return closure."""
from pathlib import Path
from itertools import product,combinations,permutations
from gzip import decompress
from base64 import b85decode
from functools import lru_cache
from collections import Counter
import json
from colorproof import decision
from rotcheck import e,planar_rotation
P=Path(__file__).resolve().parent
def K(S):return set(combinations(sorted(S),2))
def norm(w):
 D={};return tuple(D.setdefault(u,len(D))for u in w)
def check(d):
 n=d['n'];Q=[set(map(tuple,p))for p in d['pages']]
 assert not Q[0]&Q[1]
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 return set.union(*Q)
def proper(w,n,F,k):
 assert len(w)==n and set(w)==set(range(k))and all(w[u]!=w[v]for u,v in F)
def Awords(A):
 E=check(A);C=set(A['source']['old_clique']);V=set(range(12))-C
 assert len(C)==5 and K(range(12))-K(V)<=E and len(E)==58
 M=K({0,9,10,11})-{(9,11)}|K({1,7,8,11})-{(8,11)}|{(8,9)}
 assert V=={0,1,7,8,9,10,11}and M<=E
 # Two diamonds linked on their unmatched tips force four old hues.
 w=sorted(V);A0=[]
 for t in product(range(4),repeat=7):
  if t!=norm(t)or len(set(t))!=4:continue
  q=dict(zip(w,t))
  if all(q[u]!=q[v]for u,v in E&K(V)):A0.append(q)
 assert len(A0)==7
 return E,V,A0
def kernel(b,B):
 F=check(b);L={int(k):v for k,v in b['projection_left'].items()};R={int(k):v for k,v in b['projection_right'].items()}
 a,c,p,q=b['ports'];assert [a,c,p,q]==[0,1,2,3]
 ls=set(L.values());V=ls-{0,1};E=F&K(V);K6={u for u in V if all(e(u,v)in E for v in V-{u})};C5=V-K6
 assert len(K6)==6 and len(C5)==5 and len(E)==50 and all(sum(e(u,v)in E for v in C5-{u})==2 for u in C5)
 assert all(e(0,v)in F or e(1,v)in F for v in V)
 A=B['right'];B0={R[u]for u in A['kernel']};r=B0|set(R[u]for u in A['heads'])
 assert ls&r=={1,b['body_w']}and len(ls|r)==26 and len(F&K(ls|r))==135
 assert ls& (B0|{3})=={b['body_w']}
 for end in (1,3):
  uh=B0|{end};E1=F&K(uh);j={u:(2 if u==end else u)for u in uh}
  G={e(j[u],j[v])for u,v in E1};assert len(uh)==14 and len(G)==68
  # Collapse to the inherited 13-site kernel. The finite 9-colour
  # oracle verifies the required inequality, and 68>66 forces a return.
  V0=sorted(set(j.values()));M={u:i for i,u in enumerate(V0)};G0={e(M[u],M[v])for u,v in G}
  assert decision(13,G0,9)[0] is None
 g=tuple(b['missing_actual'][0])
 assert all(e(u,v)in F or (u,v)in {(0,1),(1,2),(2,3),g}for u,v in K(range(4)))
 orders={norm(w[u]for u in range(4))for w in [b['equal_word'],b['distinct_word']]}
 for w in [b['equal_word'],b['distinct_word']]:proper(w,b['n'],F,9)
 return F,orders
@lru_cache(None)
def obstruction(F0):
 F=set(F0)
 if len(F)>60:return 'Euler'
 if any(K(Q)<=F for Q in combinations(range(12),9)):return 'literal K9'
 if len(F)!=60:return None
 A={u for u in range(12)if sum(u in f for f in F)==11}
 if len(A)!=5:return None
 B={u for u in set(range(12))-A if sum(u in f for f in F)==10};R=set(range(12))-A-B
 if len(B)!=2 or len(R)!=5 or K(B)&F:return None
 if all(e(u,v)in F for u,v in product(B,R)) and all(sum(e(u,v)in F for v in R-{u})==2 for u in R):return '(K7-e) join C5'
def main():
 Z=json.loads(decompress(b85decode(''.join((P/'inputs.b85').read_text().split()))));A=Z['A'];B=Z['B']
 E,V,W=Awords(A);controls=[kernel(d,B)for d in B['charts']]
 hits=Counter();target=json.loads((P/'target.json').read_text())
 for i,(F,U)in enumerate(controls):
  for t in permutations(sorted(V),4):
   if U&{norm(w[u]for u in t)for w in W}:continue
   J=dict(enumerate(t));G=E|{e(J[u],J[v])for u,v in F&K(range(4))}
   if obstruction(frozenset(G))=='literal K9':hits['already literal K9']+=1;continue
   s=[obstruction(frozenset(G|{e(t[a],t[b])}))for a,b in ((0,1),(2,3))]
   assert any(s),(i,t,s)
   if 'literal K9'in s or 'Euler'in s:hits['one direct forbidden return']+=1
   else:hits['one (K7-e) join C5 return']+=1
 assert sum(hits.values())==448 and hits=={'already literal K9':300,'one direct forbidden return':136,'one (K7-e) join C5 return':12}
 j=next(i for i,a in enumerate(B['charts'])if a==target['B']);F,U=controls[j];J={int(u):v for u,v in target['map'].items()}
 assert not U&{norm(w[u]for u in target['ports'])for w in W}
 H=E|{e(J[u],J[v])for u,v in F};assert len(H)==203 and H==set(map(tuple,target['edges']))
 proper(target['word10'],37,H,10)
 for k in range(1,5):
  # 58 and 135 actual edges; at most 2 common edges on original
  # four marks, plus all possible extra cross/inner overlap edges.
  assert 58+135-(2+4*k+k*(k-1)//2)>6*(34-k)-12
 print('Exact-ten 37/203 control; all 448 four-label seams excluded:',dict(hits))
if __name__=='__main__':main()
