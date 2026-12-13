"""Independent checks of a genuine two-apex K8 and all stated Hall menus."""
from pathlib import Path
from itertools import combinations,product
from base64 import b85decode
from gzip import decompress
import json,sys
P=Path(__file__).resolve().parent
Q=P.parent/'guarded-private-fallback'
if not Q.exists():Q=P.parent/'guarded_private_fallback_checkpoint'
sys.path.insert(0,str(Q))
import replay as inherited
from controls import geom,word
from rotation import edge,edges,sheet
def K(U):return set(combinations(sorted(U),2))
def load():return json.loads(decompress(b85decode(''.join((P/'hall.b85').read_text().split()))))
def menus(data,N,delta,H):
 def match(v,neighbours,k):
  if k in N[v] or len(neighbours)<8:return False
  L=[]
  for c in set(range(9))-{k}:
   B=0
   for j,block in enumerate(neighbours):
    C={w for w in block if w<8}
    if C and C!={c}:continue
    if c<8 and any(c in N[w]for w in block):continue
    B|=1<<j
   L.append(B)
  L.sort(key=int.bit_count)
  D={0}
  for U in L:
   J=set()
   for T in D:
    V=U&~T
    while V:
     x=V&-V;V-=x;J.add(T|x)
   D=J
   if not D:return False
  return bool(D)
 A=[];B=[]
 for i,(row,sw,j) in enumerate(data['maps']):
  d=data['locals'][j];q=dict(row);M={u:delta[v]for u,v in q.items()};k=i//4;a=d['hinge'];V0=[[]for _ in range(29)]
  for u,v in H:V0[u].append(v);V0[v].append(u)
  def un(v):return (M[v],M[31])if v==a else (M[v],)
  assert k in N[M[a]] and k in N[M[31]]
  A.append([M[v]for v in range(29)if v!=a and match(M[v],[un(u)for u in V0[v]],k)])
  T=dict(d['tile_map'])
  B.append([M[T[v]]for v in (2,3)if match(M[T[v]],[(M[T[u]],)for u in range(9)if u!=v],k)])
 return A,B
def main():
 b=inherited.load('backup.b85');H=inherited.prior.donor();inherited.arm_word_checks(b,H,'backup')
 d=load();F=geom(d);word(d,F,9)
 n=d['n'];assert n==292 and K(range(8))<=F and d['word9'][:8]==list(range(8))
 W=d['equal_word9'];word({'n':n,'word9':W},F-{(0,1)},9);assert W[0]==W[1]
 M=d['map'];assert M==[u if u<6 else u+2 for u in range(b['n'])]
 P0=[edges(q,8)for q in d['core_pages']];U=set(product(range(2),range(2,6)))
 assert set.union(*P0)==K(range(8)) and not P0[0]&P0[1]
 for q,r in zip(P0,d['radials_rot']):sheet(8,q|U,r)
 X=K(range(8))|{edge(M[a],M[b])for a,b in edges(b['edges'],b['n'])}
 added=edges(d['added'],n);assert not added&X and F==X|added
 def matrix(E):
  N=[set()for _ in range(n)]
  for a,b in E:N[a].add(b);N[b].add(a)
  return N
 A,B=menus(b,matrix(X),M,H)
 assert list(map(len,A))==[21]*8 and list(map(len,B))==[2]*8
 A,B=menus(b,matrix(F),M,H)
 assert A==d['legacy'] and B==d['tile']
 print('Certified real K8 around two guarded apex groups',n,len(F))
 print('Necessary legacy Hall centre counts',list(map(len,A)),'of',[21]*8)
 print('Necessary guarded-tile centre counts',list(map(len,B)))
if __name__=='__main__':main()
