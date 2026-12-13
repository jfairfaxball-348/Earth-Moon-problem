"""Independent no-solver verification of fixed-mass native weight designs."""
from functools import lru_cache
from gzip import decompress
from base64 import b85decode
from pathlib import Path
import json,sys
from controls import geom,word
def labels(B):
 return [v for v in range(B.bit_length())if B>>v&1]
def limits(n,E,w,cap):
 assert len(w)==n and all(type(x) is int and x>=1 for x in w)
 F=[0]*n
 for a,b in E:F[a]|=1<<b;F[b]|=1<<a
 H=(1<<n)-1
 J={}
 stack=[(H,0,0)]
 while stack:
  allowed,S,m=stack.pop()
  J[S]=m
  for v in labels(allowed):
   b=1<<v
   allowed^=b
   stack.append((allowed&~F[v],S|b,m+w[v]))
 ex={B for B,m in J.items()if m>cap}
 minimal={B for B in ex if all((B^(1<<v))not in ex for v in labels(B))}
 return H,J,ex,minimal
def exact_under_common_vertex(H,J,ex,cap):
 pivot=H
 for S in ex:pivot&=S
 if not pivot:return None
 n=H.bit_length();T=[[]for _ in range(n)]
 for S,w in J.items():
  if w<=cap:
   for v in labels(S):T[v].append(S)
 def mass(S):
  return sum(J[1<<v]for v in labels(S))
 @lru_cache(None)
 def cover(S,r):
  if not S:return True
  if r==0 or mass(S)>cap*r:return False
  v=min(labels(S),key=lambda v:len(T[v]))
  return any(Q&S==Q and cover(S^Q,r-1)for Q in T[v])
 return sorted(S for S in ex if cover(H^S,8))
def replay(d):
 E=geom(d);n=d['n'];w=d['weight'];cap=d['cap']
 H,J,ex,minimal=limits(n,E,w,cap)
 if 'violating_classes' in d:assert {int(v)for v in d['violating_classes']}==minimal
 W=sum(w);assert W>9*cap
 if d.get('word9') is not None:
  word(d,E,9)
  assert ex
  if 'active_oversize' in d:
   assert exact_under_common_vertex(H,J,ex,cap)==d['active_oversize']
   common=H
   for mask,ww in d['active_word9'].items():
    S=int(mask);common&=S
    assert S in d['active_oversize'] and len(ww)==n and all(0<=v<9 for v in ww)
    assert all(ww[a]!=ww[b]for a,b in E)
    assert S==sum(1<<i for i,c in enumerate(ww)if c==0)
   assert set(map(int,d['active_word9']))==set(d['active_oversize'])
   assert d['forced_common_class']==labels(common)
  chosen={sum(1<<i for i,j in enumerate(d['word9'])if j==c)for c in range(9)}
  assert any(X in ex for X in chosen)
  print('Native ordinary-nine control',n,len(E),'mass/cap',W,cap,'minimal overweight classes',len(minimal))
  return False
 if ex:
  assert exact_under_common_vertex(H,J,ex,cap)==[]
  print('Native witness by exact common-overweight cover',n,len(E),len(minimal))
 else:print('Native witness by exact dual weights',n,len(E),W,cap)
 if d.get('word10') is not None:word(d,E,10)
 return True
if __name__=='__main__':
 if len(sys.argv)>1:
  for a in sys.argv[1:]:replay(json.loads(Path(a).read_text()))
 else:
  p=Path(__file__).resolve().parent/'charts.b85'
  for d in json.loads(decompress(b85decode(''.join(p.read_text().split())))):replay(d)
