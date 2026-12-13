"""Independent replay of a real K8, compact polarity, and every four-gap mode."""
from pathlib import Path
from itertools import combinations
from base64 import b85decode
from gzip import decompress
import json,sys
P=Path(__file__).resolve().parent
Q=P.parent/'guarded-private-fallback'
if not Q.exists():Q=P.parent/'guarded_private_fallback_checkpoint'
sys.path.insert(0,str(Q))
import replay as inherited
from controls import geom,word
from rotation import edge,edges
def K(U):return set(combinations(sorted(U),2))
def load():return json.loads(decompress(b85decode(''.join((P/'compact.b85').read_text().split()))))
def inverse(d,H):
 F=geom(d);word(d,F,9);assert d['n']==38 and (31,37)in F
 V=[edges(q,29)for q in d['legacy_pages']];assert set.union(*V)==H and not V[0]&V[1]
 M=dict(d['tile_map']);a=d['hinge']
 assert set(M)==set(range(10)) and len(set(M.values()))==10 and (M[0],M[1],M[2],M[3],M[9])==(a,29,30,31,37)
 T=[edges(x,10)for x in d['tile']['pages']]
 assert set.union(*T)&K(range(9))==K(range(9))-{(0,1)}
 released=edges(d['released'],38)
 assert all(37 in e and 31 not in e for e in released)
 B=[]
 for i,(q,t) in enumerate(zip(V,T)):
  s=lambda x:29 if i and x==a else x
  B.append(({edge(s(u),s(v))for u,v in q}|{edge(M[u],M[v])for u,v in t})-released)
 assert B==[edges(x,38)for x in d['pages']] and set(d['old'])==set(range(37))
 assert all(not {30,31}&set(e)for e in B[0])
 # Both gap ends must agree in eight, so their reunion recovers H.
 return F,set(d['old'])
def pocket(d,H):
 F,U,_=inherited.local(d['forward'],H,'backup')
 I,V=inverse(d['inverse'],H)
 a,b=d['guard'];M=dict(d['inverse_map']);assert M[37]==30 and M[b]==a and set(M)==set(range(38)) and len(set(M.values()))==38
 assert set(M.values())&set(range(39))=={a,30} and a in U and b in V
 assert edge(a,30)in F and edge(b,37)in I
 Q=[edges(q,39)for q in d['forward']['pages']]
 for j,p in enumerate(d['inverse']['pages']):Q[j^d['inverse_swap']]|={edge(M[u],M[v])for u,v in p}
 Q[1]-=Q[0];G=geom(d);word(d,G,9)
 assert Q==[edges(q,75)for q in d['pages']] and d['n']==75
 assert d['ports']==[32,M[30],M[31]] and d['apex']==30
 Z=[U,{M[u]for u in V}];assert Z==list(map(set,d['old'])) and Z[0]&Z[1]=={a}
 return G,Z
def count(n,F,old,Q,words,sharp):
 for name,w in words.items():
  same=name=='equal';v=int(name in ('second','different-second'))
  X=F-{(0,1)}if same else F;word({'n':n,'word9':w},X,9)
  assert w[0]==0 and w[1]==int(not same) and w[Q[0]]==v
  assert all(w[k]==(k-1 if same else k)for k in range(2,8))
  if sharp:
   fo=sum(any(w[u]==w[i]for u in S[0]-{Q[0]})for i,S in enumerate(old))
   inv=sum(any(w[u]==w[i]for u in S[1]-set(Q[1:]))for i,S in enumerate(old))
   assert (fo,inv)==((0,2)if same else (1,0))
def main():
 H=inherited.prior.donor()
 p=load();d=p['base'];g=d['pocket'];F,Z=pocket(g,H)
 B=[edges(q,8)for q in d['core_pages']];assert not B[0]&B[1] and set.union(*B)==K(range(8))
 O=[];ports=[];hinges=[]
 for i,r in enumerate(d['maps']):
  M=dict(r);a=g['guard'][0];assert set(M)==set(range(75))and len(set(M.values()))==75
  assert M[30]==i and M[a]==d['guards'][i]
  assert {M[u]for u in range(75)}&set(range(8))=={M[30],M[a]}
  for h,q in enumerate(g['pages']):B[h^i]|={edge(M[u],M[v])for u,v in q}
  O.append([{M[u]for u in U}for U in Z]);ports.append([M[u]for u in g['ports']])
  f=g['forward'];r=g['inverse'];I=dict(g['inverse_map'])
  hinges.extend([[M[f['hinge']],M[31]],[M[I[r['hinge']]],M[I[29]]]])
 assert ports[0]==d['ports'] and ports[1]==[ports[0][0],ports[0][2],ports[0][1]]
 B[1]-=B[0];G=geom(d);assert B==[edges(x,151)for x in d['pages']] and d['n']==151
 assert hinges==p['gaps']
 for name,S in p['modes']:
  assert {m for m,w in S}==set(range(16)) and len(S)==16
  for m,w in S:
   count(151,G,O,d['ports'],{name:w},False)
   assert sum((w[u]==w[v])<<i for i,(u,v)in enumerate(hinges))==m
 print('All sixteen gap states in all three named apex modes',d['n'],len(G))
 for u in (d,p['weld']):
  if u is d:
   F=G;old=O;ports=d['ports']
  else:
   F=geom(u);M=u['map'];i,j=u['identifications'][0];assert len(M)==151 and i!=j
   assert M[:8]==list(range(8)) and len(set(M))==150 and M[i]==M[j]
   R=[{edge(M[a],M[b])for a,b in q}for q in B];R[1]-=R[0]
   assert R==[edges(q,150)for q in u['pages']]
   assert all(len({M[v]for v in S})==len(S)for g0 in O for S in g0)
   old=[[{M[v]for v in S}for S in L]for L in O];ports=[M[v]for v in d['ports']]
  assert set(u['sharp_words'])=={'equal','first','second'}
  count(u['n'],F,old,ports,u['sharp_words'],True)
  print('Native compact mixed polarity',u['n'],len(F),'sharp (1,0) vs (0,2)')
if __name__=='__main__':main()
