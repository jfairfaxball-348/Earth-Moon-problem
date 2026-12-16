"""Exact surviving donor projections, with comparisons to pinned left clique sites."""
from pathlib import Path
from collections import Counter
import json,sys
R=Path(__file__).resolve().parent
chart=Path(sys.argv[1])
donor=Path(sys.argv[2])
E=set(map(tuple,json.loads(donor.read_text())['edges']))
D=json.loads(chart.read_text())
F=set(map(tuple,D['edges']));assert D['n']==30 and E<=F
blocks=[set(range(11)),{2,*range(11,19)},{12,*range(19,29)}]
assert set.union(*[{e for e in E if set(e)<=U}for U in blocks])|{(0,18),(11,21)}==E
clique=[0,1,4,5,6,7,8];fix=dict(zip(clique,range(7)))
contacts={u for u,v in F if v==29}
extra={e for e in F-E if e[1]<29}
right_special={(13,v) for v in (22,25,26,27)}
assert right_special<=extra
cross=extra-right_special
assert all(u in fix and v in blocks[1]|blocks[2] for u,v in cross)
mid={};last={}
for u,v in cross:
 q=mid if v in blocks[1] else last
 q[v]=q.get(v,0)|(1<<fix[u])
protected=sorted({fix[u]for u,v in cross if v in blocks[2]})
def e(a,b):return tuple(sorted((a,b)))
def local(U,pin,ban,probe):
 N={v:{u for u in U if e(u,v) in E}for v in U}
 R=U-pin.keys();A={u:511^ban.get(u,0)for u in U};w=dict(pin);out=Counter();seen=0
 for u,c in pin.items():
  if not A[u]>>c&1:return out
  if u in contacts:seen|=1<<c
  for v in N[u]:A[v]&=511^(1<<c)
 def walk(R,h):
  if not R:out[tuple(w[v]for v in probe),h]+=1;return
  u=min(R,key=lambda v:(A[v].bit_count(),-len(N[v]),v));S=R-{u};I=S&N[u];z=A[u]
  while z:
   b=z&-z;z^=b;w[u]=b.bit_length()-1;J=[v for v in I if A[v]&b]
   for v in J:A[v]^=b
   walk(S,h|b if u in contacts else h)
   for v in J:A[v]^=b
 walk(R,seen);return out
Left=local(blocks[0],fix,{},(0,2));midcache={};rightcache={};perms={}
def query(a,b,c):
 if (a,b,c) in perms:return perms[a,b,c]
 # Permute colours while fixing the names actually used by extra right-hand comparisons.
 Q=[-1]*9
 for i in protected:Q[i]=i
 free=iter(i for i in range(9)if i not in protected)
 for i in (a,b,c):
  if Q[i]<0:Q[i]=next(free)
 for i in range(9):
  if Q[i]<0:Q[i]=next(free)
 key=(Q[a],Q[b],Q[c])
 if key not in rightcache:
  x,y,z=key;D=last.copy();D[21]=D.get(21,0)|(1<<x)
  for v in (22,25,26,27):D[v]=D.get(v,0)|(1<<z)
  C=local(blocks[2],{12:y},D,());table=[0]*512
  for (_,m),count in C.items():table[m]+=count
  total=sum(table)
  for i in range(9):
   w=1<<i
   for v in range(512):
    if not v&w:table[v]+=table[v|w]
  rightcache[key]=total,table
 T=[0]*512
 for v in range(1,512):
  z=v&-v;T[v]=T[v^z]|(1<<Q[z.bit_length()-1])
 result=rightcache[key],T;perms[a,b,c]=result;return result
before=blocked=0
for ((a,b),u),w in Left.items():
 if (a,b)not in midcache:midcache[a,b]=local(blocks[1],{2:b},{**mid,18:mid.get(18,0)|(1<<a)},(11,12,13))
 for ((c,d,f),v),z in midcache[a,b].items():
  (number,counts),trans=query(c,d,f)
  before+=w*z*number;blocked+=w*z*counts[trans[511^(u|v)]]
assert not (before%2 or blocked%2)
expected={'wide-fold-30-152.json':(222639840000,44967312000),'wide-fold-30-160.json':(95185842480,20772877500)}
if chart.name in expected:assert (before//2,blocked//2)==expected[chart.name]
print('admissible old partitions',before//2,'isolated receiver rejects',blocked//2,'extendable', (before-blocked)//2,'right types',len(rightcache))
