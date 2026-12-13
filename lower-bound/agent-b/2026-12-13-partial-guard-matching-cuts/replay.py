"""Replay older rank-critical A donors and exact native guard/old matching language."""
from itertools import combinations,product
from pathlib import Path
from gzip import decompress
from base64 import b85decode
import json
from rotcheck import e,planar_rotation
from receiver_menus import old_matchings,profile
P=Path(__file__).resolve().parent
def K(V):return set(combinations(sorted(V),2))
def check(d):
 n=d['n'];Q=[set(map(tuple,p))for p in d['pages']]
 E=set(map(tuple,d['edges']))
 assert not Q[0]&Q[1]and set.union(*Q)==E
 for p,R in zip(Q,d['rot']):planar_rotation(n,p,R)
 return E
def word(w,n,E,k):
 assert len(w)==n and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in E)
def old(d):
 a=d['chart'];E=check(a);U={4,13};V=set(range(15))-U;H=E&K(V)
 assert a['n']==15 and K(range(15))-K(V)<=E and all(K(t)&H for t in combinations(V,3))
 word(a['word9'],15,E,9)
 # Thirteen old sites with alpha two need at least seven hues,
 # and the two true adjacent universal guards require private hues.
 M=list(old_matchings(V,E))
 assert {t[-1][0]for t in M}==V
 # Removing a guard spoke lets the old singleton share that guard;
 # removing the guard edge lets both guards share a new colour.
 A={tuple(p):w for p,w in d['old_edge_deletions']};assert set(A)==H
 for q,w in A.items():word(w,15,E-{q},8)
 actual={(q,t[-1][0])for t in M for q in t[:-1]}
 possible={(q,u)for q in K(V)-H for u in V-set(q)};blocked=possible-actual
 if len(H)==42:
  L={0,1,2,3,6,14};R={7,8,9,10,11,12};assert K(L)|K(R)<=H
  typed={(e(5,x),u)for S in (L,R)for x in S if e(5,x)not in H for u in S-{x}}
  assert blocked==typed and len(blocked)==20 and len(M)==2208
 else:assert not blocked and len(M)==1136
 return E,M
def pairs(d,F,G,M,held=None):
 O={};m=d['receivers'];U=d['guard']
 K0=[(i,j)for i,j in combinations(range(4),2)if e(m[i],m[j])in G and e(m[i],m[j])!=held]
 for i,S in enumerate(M):
  C=list(S)+[(u,)for u in U]
  X=[[j for j,W in enumerate(C)if all(e(x,u)not in G for u in W)]for x in m]
  A={''.join(str(int(x>=7))for x in V)for V in product(*X)if all(V[j]!=V[k]for j,k in K0)}
  if A:O[i]=A
 return O
def controls(d,F,M):
 G=check(d);n=d['n'];assert n==19 and len(G)==99 and G&K(range(15))==F
 V=d['receivers'];assert V==[15,16,17,18]and K(V)<=G and d['guard']==[4,13]
 assert {e(x,u)for x,u in product(V,d['guard'])if e(x,u)not in G}=={(4,15),(4,16),(13,17),(13,18)}
 P0=pairs(d,F,G,M);assert len(P0)==2208 and len(set.union(*P0.values()))==9
 word(d['word9'],n,G,9)
 counts=[]
 for q in d['held_comparisons']:
  h=tuple(q['held']);assert h in G
  w=q['full_before'];word(w,n,G-{h},9);assert w[h[0]]==w[h[1]]
  P1=pairs(d,F,G,M,h)
  assert P0.keys()==P1.keys() and all(P0[i]<=P1[i]for i in P0)
  diff={i:sorted(P1[i]-P0[i])for i in P0 if P1[i]!=P0[i]}
  assert diff==dict(q['removed']);counts.append((h,len(diff),sum(map(len,diff.values()))))
 print('Native exact-nine 19/99 partial-guard comparisons;',counts)
if __name__=='__main__':
 d=json.loads(decompress(b85decode(''.join((P/'charts.b85').read_text().split()))))
 F,M=old(d['donors'][0])
 for a in d['donors'][1:]:old(a)
 print('Six A apex donors exact-9 and edge-critical; complete singleton/pair evidence.')
 for a in d['controls']:controls(a,F,M)
