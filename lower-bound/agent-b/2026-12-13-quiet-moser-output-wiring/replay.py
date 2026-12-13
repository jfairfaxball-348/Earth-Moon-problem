"""Exact proper-nine logic in native port-linked Moser forests."""
import gzip,base64,json
from pathlib import Path
from itertools import product,combinations
from rotcheck import planar_rotation,e
D=json.loads(gzip.decompress(base64.b64decode((Path(__file__).parent/'cert.b64').read_bytes())))
M={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
F0=set(combinations(range(6),2))|set(product(range(6),range(6,13)))|{e(u+6,v+6)for u,v in M}
assert not any(all(w[u]!=w[v]for u,v in M)for w in product(range(3),repeat=7))
def pages(d):
 Q=[set(map(tuple,p))for p in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(d['n'],p,r)
 return Q
def word(w,n,E,L,z):
 assert len(w)==n and all(0<=v<9 for v in w) and all(w[u]!=w[v]for u,v in E)
 assert ''.join(str(int(w[u]==w[v]))for u,v in L)==z
def image(E,j):return {e(j[u],j[v])for u,v in E}
for c in D:
 a=c['source'];N=c['tiles'];J=[{int(u):v for u,v in x.items()}for x in c['maps']]
 s=a['slot'];r=a['anchor'];L=list(map(tuple,a['flags']));A=pages(a);Y=set.union(*A)
 assert Y|set(L+[tuple(s)])==F0 and Y.isdisjoint(set(L+[tuple(s)]))
 w=next(u for u in s if u!=r);assert all(e(w,v)in Y for f in L for v in f if v!=r)
 for z,b in a['words'].items():word(b,13,Y,L+[tuple(s)],z)
 assert set(a['words'])=={'001','010','100','110'}
 out=[w];used=set(range(13));LL=L.copy()
 for index,(d,M0,j) in enumerate(zip(N,J,c['topology'])):
  assert 0<=j<len(out)
  p=pages(d);E=set.union(*p);m=d['n'];fl=list(map(tuple,d['flags']));q=d['quiet'];b=d['anchor'];s=tuple(d['slot'])
  z=next(u for u in fl[q]if u!=b)
  assert all(not(any(b in e for e in q0)and any(z in e for e in q0))for q0 in p)
  assert M0[b]==r and M0[z]==out[j] and set(M0.values())&used=={r,out[j]}
  assert len(set(M0.values()))==m
  used.update(M0.values())
  w=next(u for u in s if u!=b);out.append(M0[w])
  p0=[p[u^d['arranged_phase']]for u in (0,1)]
  A=[k|image(y,M0)for k,y in zip(A,p0)]
  LL.extend((e(*(M0[u]for u in fl[1-q])),e(*(M0[u]for u in s))))
  for x,msg in d['words'].items():word(msg,m,E,fl+[s],x)
  assert set(d['words'])=={''.join(map(str,t))for t in product(range(2),repeat=3)}-{'110'}
  collapse={u:u for u in range(m)}
  for f in fl:
   v=next(u for u in f if u!=b);collapse[v]=b
  assert image(E|{s},collapse)==image(F0,collapse)
 P=pages(c);assert P==A and LL==list(map(tuple,c['flags'])) and sorted(used)==list(range(c['n']))
 W={}
 for p in product(('00','01','10','11'),repeat=1+len(N)):
  g=[int(p[0]=='00')]
  for j,b in zip(c['topology'],p[1:]):
   y,z=map(int,b)
   if g[j] and y and not z:break
   g.append(z)
  else:W[''.join(p)]=True
 assert set(c['words'])==set(W)
 for s,w in c['words'].items():word(w,c['n'],set.union(*P),LL,s)
 print('Exact native shared-reference wiring',c['name'],c['n'],list(map(len,P)),len(W),'modes')
assert len(D)==3
