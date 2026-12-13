"""The mixed soft/literal seam and its complete-exact-ten abstract extension."""
from itertools import combinations
from pathlib import Path
import json,sys
P=Path(__file__).resolve().parent
L=P.parent/'native-proxy-colour-languages'
if not L.exists():L=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(L))
from controls import geom,word
def e(u,v):return tuple(sorted((u,v)))
def C(V):return set(combinations(sorted(V),2))
def setup(D):
 assert D['n']==27 and D['slots']==[0,1] and D['shared']==2
 M=list(map(dict,D['maps']));F=set();A=D['anchors'];seen=set()
 Pairs=[]
 for i,m in enumerate(M):
  A0=[10,11]if i==0 else [9,10];p=[m[x]for x in A0];Pairs+=p
  assert len(set(m.values()))==len(m) and set(m)==(set(range(12))if i==0 else set(range(1,11)))
  V=set(m.values());S=set([0,1,2]if i==1 else [0,1]) if i else set()
  assert seen&V==S;seen|=V
  old=set(m)-set(A0);slots={6,7}if i==0 else {2,3};assert {m[u]for u in slots}=={0,1}
  if not i:
   H=set(range(5,10));R=set(range(5))
   oldE=C(H)|{e(u,v)for u in H for v in R}|{(0,1),(1,2),(2,3),(3,4),(0,4)}
  else:oldE=C(old)
  F|={e(m[u],m[v])for u,v in oldE|{e(v,z)for v in old-slots for z in A0}|{tuple(A0)}}
 assert sorted(Pairs)==sorted(A) and len(set(Pairs))==6
 assert len(seen)==27 and seen==set(range(27))and len(F)==135
 return F
def run():
 a=json.loads((P/'native.json').read_text());E=geom(a);F=setup(a);assert F<=E
 word(a,E,9)
 if 'word8'in a:word(a,E,8)
 print('actual mixed native assembly with a shared old triangle',a['n'],len(E))
 if (P/'target.json').exists():
  b=json.loads((P/'target.json').read_text());T={tuple(f)for f in b['edges']};assert setup(b)==F and T==F|C(a['anchors'])and len(T)==147
  word(b,T,10)
  print('exact ten by the three different pair hits and explicit ten-word',b['n'],len(T),'no split asserted')
if __name__=='__main__':run()
