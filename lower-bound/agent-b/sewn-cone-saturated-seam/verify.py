"""Replay the sparse cone colour proof and the pin-seam geometric bounds."""
from itertools import combinations,product
from pathlib import Path
import json
P=Path(__file__).resolve().parent
def edge(u,v):
 assert u!=v
 return min(u,v),max(u,v)
def K(U):return set(combinations(sorted(U),2))
def E(d):
 n=d['n'];X={tuple(e)for e in d['edges']}
 assert len(X)==len(d['edges']) and all(0<=u<v<n for u,v in X);return X
def words(d):
 F=E(d);w=d['word10']
 assert len(w)==d['n'] and set(w)==set(range(10))
 assert all(w[u]!=w[v]for u,v in F)
def cone(d):
 # Each of the two K7-edge banks forces its gap ends equal at six;
 # the actual bridge conflicts, so the bank needs seven colours.
 A=range(2,9);B=range(8,15);Z=[0,1]
 R=(K(A)-{(7,8)})|(K(B)-{(8,9)})|{(7,9)}|{(0,1)}|{edge(a,u)for a,u in product(Z,range(2,15))}
 assert R==E(d['source'])
 S=set(d['split']);assert set(range(1,15))>S and S
 F=R-{(0,1)}
 F|={edge(u+14,v+14)for u,v in R if u!=0}
 F|={edge(0 if j in S else 1,j+14)for j in range(1,15)}
 F|={(u,29)for u in range(29)}
 assert d['n']==30 and F==E(d)
 # Left rank-nine source minus axis: a putative eight-word equates
 # the axis endpoints, then reunion on the second side restores a
 # proper eight-word of its rank-nine source. Apex needs a tenth hue.
 words(d)
def scope(kind,d,left_certificate,right_certificate):
 if kind=='cone':
  cone(d);M=list(range(30))
 else:
  s=d['source'];cone(s);M=d['map'];a,b=d['merge']
  assert len(M)==s['n'] and set(M)==set(range(d['n'])) and d['n']==29
  assert M[a]==M[b] and len(set(M))==len(M)-1
  assert {edge(M[u],M[v])for u,v in E(s)}==E(d)
  words(d)
 a,b,z=M[0],M[1],M[29]
 A={M[i]for i in range(15)}|{z}
 B={a,b,z}|{M[i]for i in range(15,29)}
 X=A&B-{a,b,z};U=A-B;V=B-A;F=E(d)
 assert A|B==set(range(d['n'])) and len(X)==(kind=='quot') and U and V
 assert not ({edge(u,v)for u,v in product(U,V)}&F)
 assert edge(a,b) not in F and {edge(u,i)for i,u in product((a,b),U)}<=F
 C={min(U)}
 while (N:={v for v in U-C if any(edge(u,v)in F for u in C)}):C|=N
 assert C==U
 S=set(left_certificate);T=set(right_certificate)
 assert len(S)==9 and {a,b}<=S<=A-X and K(S)<=(F|{edge(a,b)})
 assert len(T)==8 and T<=B-{a,b}-X and K(T)<=F
 assert all(edge(v,a)in F or edge(v,b)in F for v in T)
 cap=6*d['n']-14+int(bool(X) and edge(z,next(iter(X)))in F)
 m=sum(u in U|{z} and v in U|{z} for u,v in F);cap_local=4*len(U)
 if kind=='quot':
  assert len(F)==162>cap==161
  print(kind,d['n'],len(F),'seam capacity',cap,'excluded')
 else:
  assert len(F)==164 and cap==166 and len(U)==13 and m==54>cap_local==52
  print(kind,d['n'],len(F),'local old-plus-apex',m,'capacity',cap_local,'excluded')
if __name__=='__main__':
 for item in json.loads((P/'cones.json').read_text()):scope(*item)
