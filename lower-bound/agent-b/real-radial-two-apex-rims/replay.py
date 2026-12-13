"""Independent proof replay for real radials, distinct apex colours and a shared outlet."""
from pathlib import Path
from itertools import combinations,product
from base64 import b85decode
from gzip import decompress
import json,sys
P=Path(__file__).resolve().parent
Q=P.parent/'native-proxy-colour-languages'
if not Q.exists():Q=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(Q))
import verify as prior
from rotation import edge,edges,sheet
from controls import geom,word
def load(name):return json.loads(decompress(b85decode(''.join((P/name).read_text().split()))))
def quad(A):return set(combinations(sorted(A),2))
def local(d,E):
 F=geom(d);word(d,F,9);assert d['n']==31 and E<=F
 z,p=d['held'];assert (z,p)==(30,29) and edge(p,z)in F
 orig=d.get('colour_source',d['source']);T=set(orig['proxy_sites'])
 assert T and T<=set(range(29))
 for u,v in E:
  if u in T:assert edge(v,p)in F
  if v in T:assert edge(u,p)in F
 for j,u in enumerate(d['quiet']):
  assert all(u not in e for e in d['pages'][j])
 return F,T
def aperture(d0,E):
 Z=d0['source'];n=Z['n'];R=set(Z['rim']);F=geom(d0);word(d0,F,9)
 B=set.union(*(edges(q,n)for q in Z['rim_core']))|{edge(a,b)for h,a,b in Z['new_edges']}
 arms=[]
 for g,M0 in zip(Z['locals'],Z['maps'],strict=True):
  X,T=local(g,E);M=dict(M0);assert M[30]==0 and len(set(M.values()))==31
  B|={edge(M[u],M[v])for u,v in X}
  O={M[u]for u in range(29)if u not in T and edge(M[u],0)not in F}
  assert O and not O&R
  arms.append(O)
 assert F==B|edges(d0['added_radial'],n) and not B&edges(d0['added_radial'],n)
 assert all(edge(0,r)in F for r in R) and set(map(tuple,d0['added_radial']))<={(0,r)for r in R}
 assert all(not (a&b)for a,b in combinations(arms,2))
 w=d0['word9'];assert all(any(w[u]==w[0]for u in S)for S in arms)
 print('Actual completed Agent A radials',n,len(F),'compulsory private apex-hue sites',len(arms))
def dual(d,E):
 n=d['n'];F=geom(d);word(d,F,9);R=set(range(2,6));K=quad(range(6));B=[edges(a,6)for a in d['central_pages']]
 assert set.union(*B)==K and set(product(range(2),R))<=B[0]&B[1]
 M=d['old_to_new'];N=set(range(n));assert set(M)==N and M[:6]==list(range(6))
 Q=[set(b)for b in B];V=[];U=[]
 for i,(s,J,h)in enumerate(d['local_mounts']):
  G,T=local(s,E);A=dict(J);m={u:M[v]for u,v in A.items()}
  assert set(m)==set(range(31))and len(set(m.values()))==31
  z,p=30,29;k=i//4;b=i%4;a0,a1=s['quiet'][::1-2*h]
  assert (m[z],m[a0],m[a1])==(k,2+b,2+((b-1)%4))
  assert {edge(m[a],m[b])for a,b in G}<=F
  for j,q in enumerate(s['pages']):Q[j^h]|={edge(m[a],m[b])for a,b in q}
  X={m[u]for u in range(29)};V.append(X)
  old={m[u]for u in range(29)if u not in T};U.append(old)
  assert m[p]not in X and m[z]not in X
 assert len(V)==8 and all(not (a&b)-R for k in (0,4)for a,b in combinations(V[k:k+4],2))
 Q[1]-=Q[0];assert set.union(*Q)==edges(d['base_edges'],n)
 for h,a,b in d['extra_contacts']:
  e=edge(a,b);assert e not in Q[0]|Q[1];Q[h].add(e)
 assert Q==[edges(x,n)for x in d['pages']] and K<=F
 return F,R,U
def quota(d,source,E):
 F,R,U=dual(source,E);n=d['n'];r=d['open_outlet'];G=geom(d)
 assert n==source['n'] and r in R and d['real_held_edge']==[0,1] and G==F-{(0,r),(1,r)}
 A=[];I=[]
 for i,S in enumerate(U):
  k=i//4;T={x for x in S if edge(x,k)not in G}
  assert T and T&R<= {r}
  if r in T:I.append(i)
  A.append(sorted(T-R))
 assert A==d['eligible_private'] and I==d['incident_donors']
 assert len(I)==4 and sum(i<4 for i in I)==2
 for h,val in {'z':(0,1,0),'q':(0,1,1),'neither':(0,1,2),'same':(0,0,0)}.items():
  w=d['certificates'][h]['word9'];H=G-{(0,1)}if h=='same'else G
  word({'n':n,'word9':w},H,9);assert (w[0],w[1],w[r])==val
  counts=[sum(any(w[u]==w[k]for u in A[i])for i in range(4*k,4*k+4))for k in (0,1)]
  assert counts==d['certificates'][h]['private_counts']=={'z':[2,4],'q':[4,2],'neither':[4,4],'same':[2,2]}[h]
 print('Native held private-quota relay',n,len(G),'private demands 2+4, 4+2 or 4+4; with equal ends 2+2')
if __name__=='__main__':
 E=prior.donor()
 for d in load('real-radials.b85'):aperture(d,E)
 d=load('dual.b85');F,R,U=dual(d,E)
 W=d['word9'];assert all(any(u not in R and edge(u,i//4)not in F and W[u]==W[i//4]for u in S)for i,S in enumerate(U))
 print('Two apex colours forced in four distinct private sites each',d['n'],len(F))
 quota(load('quota.b85'),d,E)
