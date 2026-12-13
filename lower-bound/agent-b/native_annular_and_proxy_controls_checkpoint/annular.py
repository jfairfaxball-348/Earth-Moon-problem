"""Check two actual root splits on separate labelled donor bodies; no solver required."""
from gzip import decompress
from base64 import b85decode
from pathlib import Path
import json
from controls import geom,word
from rotation import edge
P=Path(__file__).resolve().parent
def split(d,hold):
 E=geom(d);old=d['source'];n=d['n'];m=n-1;u=d['split_root']
 assert old['n']==m and tuple(hold)==edge(u,m)
 F=geom(old);before={e for e in F if u not in e}
 A,B=map(set,d['contacts'])
 assert A|B=={b if a==u else a for a,b in F if u in (a,b)}
 assert E==before|{tuple(hold)}|{edge(u,v)for v in A}|{edge(m,v)for v in B}
 p=d['pre_word9'];assert len(p)==n and set(p)==set(range(9)) and p[u]==p[m]
 assert all(p[a]!=p[b]for a,b in E-{tuple(hold)})
 word(d,E,9)
 return E
def bits(M):
 while M:
  b=M&-M;M^=b;yield b.bit_length()-1
def lower(d,E):
 old=d['source']['source'];n=old['n'];r,s=d['reserved_first'][0],d['reserved_second'][0]
 w=old['weight'];cap=old['cap']//2
 assert len(w)==n and all(x>=0 and type(x)is int for x in w) and 2*cap==old['cap']
 E0=geom(old);A=[0]*n
 for u,v in E0:A[u]|=1<<v;A[v]|=1<<u
 for kind,groups in (('interleaved',[range(0,n,2),range(1,n,2)]),
                     ('contiguous',[range(0,n//2),range(n//2,n)])):
  V=[set(g)for g in groups]
  if (r in V[0])==(s in V[0]):continue
  valid=True;remaining=[]
  for g,v in zip(V,[r,s] if r in V[0] else [s,r]):
   top=0
   def scan(S,z):
    nonlocal top
    if z>cap:return False
    top=max(top,z)
    for u in list(bits(S)):
     S^=1<<u
     if not scan(S&~A[u],z+w[u]):return False
    return True
   if sum(w[u]for u in g)!=9*cap or not scan(sum(1<<u for u in g),0):
    valid=False;break
   H=g-{v}
   assert {e for e in E0 if set(e)<=H}=={e for e in E if set(e)<=H}
   remaining.append(9*cap-w[v])
  if valid and all(W>8*cap for W in remaining):
   print('Two separate unchanged rank-nine donor interiors:',kind,remaining,cap)
   return True
 return False
def replay(d):
 src=d['source'];old=src['source']
 a,b=d['reserved_first'],d['reserved_second']
 assert tuple(a)==tuple(src['reserved_edge']) and a[0]%2==0 and b[0]%2==1
 E0=split(src,a);E=split(d,b)
 assert tuple(a)in E0 and tuple(a)in E and len(set(a+b))==4
 assert old['n']+2==d['n']
 q=lower(d,E);assert q
 print('Annular double split',d['n'],len(E),'ordinary nine-word checked',q,tuple(a),tuple(b))
if __name__=='__main__':
 for d in json.loads(decompress(b85decode(''.join((P/'charts.b85').read_text().split())))):replay(d)
