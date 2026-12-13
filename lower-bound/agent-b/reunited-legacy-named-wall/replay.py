"""Check actual old-body reunions and an exact local named-hue menu."""
from pathlib import Path
from itertools import combinations,product
from functools import lru_cache
from gzip import decompress
from base64 import b85decode
import json,sys
P=Path(__file__).resolve().parent
Q=P.parent/'native-proxy-colour-languages'
if not Q.exists():Q=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(Q))
from controls import geom,word
from rotation import edge,edges
def load(k):return json.loads(decompress(b85decode(''.join((P/k).read_text().split()))))
def K(U):return set(combinations(sorted(U),2))
def induced(E,U):return {e for e in E if set(e)<=U}
def proper(d):
 F=geom(d);word(d,F,9);assert K(range(8))<=F
 w=d['equal_word9'];word({'n':d['n'],'word9':w},F-{(0,1)},9);assert w[0]==w[1]
 return F
def old(rows,F):
 G=[];A=set(range(5));B=set(range(5,12))
 for i,(r,p) in enumerate(rows):
  M=dict(enumerate(r));E=edges(p,12);E0=induced(E,B)
  assert set(M)==set(range(12)) and len(set(M.values()))==12
  assert E==K(A)|set(product(A,B))|E0
  assert all(any(w[u-5]==w[v-5]for u,v in E0)for w in product(range(3),repeat=7))
  assert {edge(M[u],M[v])for u,v in E}<=F
  G.append(set(r))
 assert set.union(*G)&{0,1}==set()
 for i,j in combinations(range(4),2):
  for u in G[i]&G[j]:assert edge(u,i//2)in F and edge(u,j//2)in F
 # Every old rank-nine body uses each apex hue, and shared sites
 # cannot count toward either body's occurrence.
def bodies(data,F):
 rows=[]
 for R,E in data:
  C=[]
  for x in product(range(4),repeat=7):
   if len(set(x))!=4 or any(x[u-5]==x[v-5]for u,v in E if u>=5):continue
   O=[tuple(k+5 for k,v in enumerate(x)if v==j)for j in range(4)]
   if O!=sorted(O):continue
   C.append([(i,)for i in range(5)]+O)
  def match(A):
   M={0}
   for v in sorted(A,key=int.bit_count):
    Y=set()
    for B in M:
     W=v&~B
     while W:
      u=W&-W;W-=u;Y.add(B|u)
    M=Y
    if not M:return False
   return True
  sat=0;S=set()
  for Q in C:
   A=[]
   for U in Q:
    if any(edge(R[u],R[v])in F for u,v in combinations(U,2)):A.append(0);continue
    q=511
    for u in U:
     a=R[u]
     if a<8:q&=1<<a
     else:
      for j in range(8):
       if edge(a,j)in F:q&=~(1<<j)
    A.append(q)
   if not match(A):continue
   sat+=1
   for j,z in enumerate(A):
    if z&256 and match(A[:j]+[256]+A[j+1:]):S.update(R[u]for u in Q[j])
  rows.append([sat,sorted(S)])
 return rows
def cap(F,X):
 return sum(not any(u!=v and edge(u,v)in F for u,v in combinations(t,2))for t in product(*(s for m,s in X)))
def main():
 X=load('reunion.b85');p=X['reunion'];F=proper(p)
 parent=edges(X['parent_edges'],79);M=p['map'];assert len(M)==79 and p['n']==75 and F=={edge(M[u],M[v])for u,v in parent}
 assert all(M[a]==M[b]for a,b in p['identifications'])
 old(X['old'],F);print('Four reunited old rank-nine bodies in a native K8 graph',p['n'],len(F))
 a=X['alias'];G=proper(a);M=a['map'];assert len(M)==75 and a['n']==73 and M[:8]==list(range(8))
 assert G=={edge(M[u],M[v])for u,v in F}
 Ra=[([M[u]for u in R],E)for R,E in X['old']]
 assert all(len(set(R))==12 for R,E in Ra);old(Ra,G)
 m=bodies(Ra,G);assert m==a['menus']
 print('Actual named old-reference aliases',a['n'],len(G),'exact local spare sites',[len(q)for v,q in m])
 t=X['trim'];H=proper(t);V=t['retained'];B={u:i for i,u in enumerate(V)}
 assert H=={edge(B[a],B[b])for a,b in F if {a,b}<=set(V)}
 T=[([B[u]for u in R],E)for R,E in X['old']];old(T,H)
 q=X['palette'];J=proper(q);assert q['n']==t['n'] and H<=J
 Y=bodies(T,J);Y0=bodies(T,H);assert Y==q['menus']
 b=cap(H,Y0);c=cap(J,Y);assert c==q['score'][1]
 print('Trimmed and reshaped native legacy chart',q['n'],len(J),'necessary spare-centre tuple counts',b,c)
if __name__=='__main__':main()
