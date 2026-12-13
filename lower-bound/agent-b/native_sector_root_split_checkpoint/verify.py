"""Independent ordinary-nine replay on native split-root controls or a complete closing edge."""
from pathlib import Path
from gzip import decompress
from base64 import b85decode
import sys,json
from functools import lru_cache
from controls import geom,word
from rotation import edge
def masks(S):
 while S:
  b=S&-S;S^=b;yield b.bit_length()-1
def configure(d,final=None):
 E=geom(d);N=d['n'];n=N-1;v=d['split_root'];H=(1<<n)-1-(1<<v)
 xy=edge(v,n);assert tuple(d['reserved_edge'])==xy and xy in E
 old=geom(d['source']);D={e for e in old if v not in e}
 w=d['source']['weight'];k=d['source']['cap'];assert len(w)==n and sum(w)==9*k and sum(w)-w[v]>8*k
 A0=[set(),set()]
 for x,y in E-D-{xy}:
  assert x in (v,n) or y in (v,n)
  i=0 if v in (x,y)else 1
  oldv=y if x in (v,n)else x
  A0[i].add(oldv)
 assert A0==list(map(set,d['contacts'])) and D<=E
 assert A0[0]|A0[1]=={x if y==v else y for x,y in old if v in (x,y)}
 Q=d['pre_word9'];assert len(Q)==N and Q[v]==Q[n] and set(Q)==set(range(9))
 assert all(Q[x]!=Q[y]for x,y in E-{xy})
 if final is not None:
  assert E<=final
  for x,y in final-E:
   if v in (x,y):A0[0].add(y if x==v else x)
   elif n in (x,y):A0[1].add(y if x==n else x)
   else:D.add((x,y))
  E=final
 A=[0]*n
 for x,y in D:A[x]|=1<<y;A[y]|=1<<x
 L={};Z=[[]for _ in range(n)]
 def scan(S,B,c):
  assert c<=k
  if B:
   L[B]=c
   for x in masks(B):Z[x].append(B)
  for x in list(masks(S)):
   S^=1<<x;scan(S&~A[x],B|(1<<x),c+w[x])
 scan(H,0,0)
 @lru_cache(None)
 def wt(S):return sum(w[x]for x in masks(S))
 @lru_cache(None)
 def cover(S,r):
  if not S:return True
  if not r or wt(S)>r*k:return False
  x=min(masks(S),key=lambda i:len(Z[i]))
  return any(c&S==c and L[c]>=wt(S)-(r-1)*k and cover(S^c,r-1)for c in Z[x])
 X=[sum(1<<j for j in p)for p in A0]
 F0,F1=[[c for c in L if not c&m]for m in X]
 O=[(a,b)for a in F0 for b in F1 if not a&b and cover(H^a^b,7)]
 if final is None:assert len(O)==d['ordered_coexistence']
 return E,O,v
def verify(d):
 if 'reserved_second'in d:
  E=geom(d);original=geom(d['source']);n=d['n'];v=d['split_root'];s=n-1
  assert d['source']['n']==s
  H=tuple(d['reserved_second']);C=tuple(d['reserved_first'])
  assert H==edge(v,s) and H in E and C in E and C in original
  P={e for e in original if v not in e}
  X,Y=map(set,d['contacts'])
  assert X|Y=={b if a==v else a for a,b in original if v in (a,b)}
  assert E==P|{H}|{edge(v,u)for u in X}|{edge(s,u)for u in Y}
  w=d['pre_word9'];assert len(w)==n and set(w)==set(range(9)) and w[v]==w[s]
  assert all(w[a]!=w[b]for a,b in E-{H})
  word(d,E,9);print('Native double held-sector chart',n,len(E),'admits nine')
  return
 if 'split_root'in d:
  E,S,v=configure(d)
  if S:word(d,E,9)
  else:word(d,E,10)
  print('Native root-sector split',d['n'],len(E),'retained ordered pairs',len(S))
  return
 d0=d['source'];A,O,v=configure(d0);E=geom(d);assert A<=E and d['n']==d0['n']
 if 'pre_word9' in d:
  q=d['pre_word9'];h=tuple(d0['reserved_edge'])
  assert q==d0['pre_word9'] and all(q[a]!=q[b]for a,b in E-{h})
 if 'exact_remaining'in d:
  _,S,_=configure(d0,final=E)
  assert len(S)==d['exact_remaining']
  word(d,E,9 if S else 10)
  print('Native split-root residual recheck',d['n'],len(E),'exact remaining',len(S))
  return
 n=d['n']-1
 def alive(a,b):
  a|=1<<v;b|=1<<n
  return not any(((a>>u)&(a>>v0)&1)or((b>>u)&(b>>v0)&1)for u,v0 in E-A)
 z=sum(alive(a,b)for a,b in O)
 if 'retained_pair_upper'in d:assert z==d['retained_pair_upper']
 if d.get('word9'):
  word(d,E,9);assert z
 else:
  assert z==0;word(d,E,10)
 print('Native split-root additional chords',d['n'],len(E),'remaining pair upper bound',z)
if __name__=='__main__':
 if len(sys.argv)>1:
  for s in sys.argv[1:]:verify(json.loads(Path(s).read_text()))
 else:
  P=Path(__file__).resolve().parent/'charts.b85'
  for d in json.loads(decompress(b85decode(''.join(P.read_text().split())))):verify(d)
