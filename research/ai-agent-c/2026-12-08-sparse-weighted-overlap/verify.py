"""Exact standard-library replay of the sparse weighted overlap packet."""
import itertools as it,json,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('certificate.json')
q=json.loads(p.read_text())
def edge(u,v):return tuple(sorted((u,v)))
def edges(n,L):
 E=set(map(tuple,L));assert len(E)==len(L) and all(0<=u<v<n for u,v in E);return E
def proper(n,E,w,k):
 assert len(w)==n and all(0<=x<k for x in w) and all(w[u]!=w[v] for u,v in E)
def maxset(n,E,w,clique=False):
 A=[{v for v in range(n) if v!=u and ((edge(u,v) in E)==clique)} for u in range(n)]
 def rec(S,weight):
  best=weight
  while S:
   u=min(S);S.remove(u);best=max(best,rec(S&A[u],weight+w[u]))
  return best
 return rec(set(range(n)),0)
def rotation(n,P,R):
 assert len(R)==n
 D={(u,v) for u,L in enumerate(R) for v in L}
 assert len(D)==sum(map(len,R))==2*len(P) and {edge(u,v) for u,v in D}==P
 assert all((v,u) in D for u,v in D)
 unseen=set(range(n))
 while unseen:
  C=[unseen.pop()]
  for u in C:
   for v in R[u]:
    if v in unseen:unseen.remove(v);C.append(v)
  L={(u,v) for u in C for v in R[u]};m=len(L)//2;f=int(m==0)
  while L:
   a=b=min(L)
   while b in L:
    L.remove(b);u,v=b;b=(v,R[v][(R[v].index(u)+1)%len(R[v])])
   assert a==b;f+=1
  assert len(C)-m+f==2
def pages(x):
 n=x['n'];P=[edges(n,L) for L in x['pages']];assert len(P)==2 and not P[0]&P[1]
 for E,R in zip(P,x['rotations']):rotation(n,E,R)
 return P,P[0]|P[1]
def cover(n,E,C,d,total):
 assert sum(c for I,c in C)==total and all(c>0 and all(edge(u,v) not in E for u,v in it.combinations(I,2)) for I,c in C)
 assert all(sum(c for I,c in C if u in I)==d for u in range(n))
D=q['donor'];P,E=pages(D);assert D['n']==29 and len(E)==134
proper(29,E,D['word'],9);assert maxset(29,E,[1]*29,True)==7
assert sum(D['weights'])==48 and maxset(29,E,D['weights'])==6
cover(29,E,D['cover'],D['cover_denominator'],96)
N=q['native'];P2,F=pages(N);assert N['n']==85 and len(F)==405 and list(map(len,P2))==[195,210]
proper(85,F,N['word'],9);assert maxset(85,F,[1]*85,True)==7
M=N['maps'];assert len(M)==3 and all(len(m)==29 and m[11]==0 and len(set(m))==29 for m in M)
assert all(set(m)&set(t)=={0} for m,t in it.combinations(M,2))
Y=[m[24] for m in M]
assert F=={edge(m[u],m[v]) for m in M for u,v in E}|set(it.combinations(sorted(Y),2))
S=N['support'];assert S==[u for u,w in enumerate(N['weights']) if w>0] and len(S)==31
idx={u:i for i,u in enumerate(S)};H={edge(idx[u],idx[v]) for u,v in F if u in idx and v in idx};W=[N['weights'][u] for u in S]
assert len(H)==150 and sum(W)==49 and maxset(31,H,W)==6
cover(31,H,N['support_cover'],N['cover_denominator'],147)
A=q['A'];PA,part=pages(A);AE=edges(28,A['edges']);assert len(AE)==148 and len(part)==142 and part<=AE
proper(28,AE,A['word'],10);assert maxset(28,AE,[1]*28)==3
T=q['splice'];PT,part2=pages(T);TE=edges(55,T['edges']);assert len(TE)==295 and len(part2)==282 and part2<=TE
proper(55,TE,T['word'],10);assert maxset(55,TE,[1]*55)==6 and maxset(55,TE,[1]*55,True)==8
M=T['maps'];pairs=T['source_pairs'];assert len(M)==2 and set(M[0])&set(M[1])=={0}
assert all(len(m)==28 and len(set(m))==28 and m[x]==0 for m,(x,y) in zip(M,pairs))
assert TE=={edge(m[u],m[v]) for m,e in zip(M,pairs) for u,v in AE-{tuple(e)}}|{tuple(T['bridge'])}
assert T['bridge']==[m[y] for m,(x,y) in zip(M,pairs)]
print('verified donor fractional 8; native 85/405, K8-free exact nine, fractional lower 49/6; core 31/150 exact fractional 49/6; A 142/148; splice 55/295 exact ten and partial 282/295')
