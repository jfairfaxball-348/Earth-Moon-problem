"""Check native positive and negative clauses with actual bridge edges."""
from itertools import combinations,product
from pathlib import Path
import json
from rotcheck import planar_rotation,e
P=Path(__file__).parent
def K(U):return {e(u,v)for u,v in combinations(U,2)}
def read(d):
 n=d['n'];Q=[set(map(tuple,p))for p in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 return set.union(*Q)
def word(w,E,n,K=9):
 assert len(w)==n and all(0<=c<K for c in w) and all(w[a]!=w[b]for a,b in E)
def bits(w,L):return ''.join(str(int(w[u]==w[v]))for u,v in L)
def positives(d):
 E=read(d);n=d['n'];L=d['flags'];h=tuple(d['held']);Q0=[tuple(e)for e in d['removed']]
 J={int(a):b for a,b in d['map'].items()}
 assert n==19 and len(E)==85 and h in E and len(set(J.values()))==10
 assert set(J.values())&set(range(10))=={Q0[0][0]}and J[Q0[1][0]]==Q0[0][0]
 assert h==e(Q0[0][1],J[Q0[1][1]])
 Z={(6,7),(8,9)};R0=K(range(10))-Z-{e(*Q0[0])};R1=K(range(10))-Z-{e(*Q0[1])}
 assert all(set(s).isdisjoint(set(sum(tuple(Z),())))for s in Q0)
 assert E==R0|{e(J[a],J[b])for a,b in R1}|{h}
 assert list(map(tuple,L))==sorted(Z)+[e(J[a],J[b])for a,b in sorted(Z)]
 w=d['before'];word(w,E-{h},n);assert bits(w,L)=='0000'and w[h[0]]==w[h[1]]
 assert set(d['words'])=={''.join(t)for t in product('01',repeat=4)}-{'0000'}
 for k,w in d['words'].items():word(w,E,n);assert bits(w,L)==k
 # With every flag false each old plate minus one slot could add the
 # two comparison edges. This gives K10-e on its old body, forcing
 # equality across its unique removed slot. The actual bridge
 # cannot join two copies of the common root hue.
 print('19/85 native OR4, all 15 supported words and the actual held bridge.')
if __name__=='__main__':
 positives(json.loads((P/'positive.json').read_text()))

def fold_map(n,P):
 d=list(range(n))
 for a,b in P:
  u,v=d[a],d[b]
  if u!=v:d=[u if x==v else x for x in d]
 return d

def clique9(N,E):
 adj=[set()for u in range(N)]
 for u,v in E:adj[u].add(v);adj[v].add(u)
 def go(S,k):
  if k==0:return True
  P=set(S)
  while len(P)>=k:
   x=max(P,key=lambda u:(len(adj[u]&P),-u));P.remove(x)
   if go(P&adj[x],k-1):return True
  return False
 return go(range(N),9)

def cone(F,J):
 V=set(J);A={e(J[u],J[v])for u,v in F}
 assert len(V)==12 and len(A)==61
 B={u for u in V if sum(u in p for p in A)==11}
 C=V-B
 assert len(B)==7 and len(C)==5
 assert K(B)|{e(u,v)for u in B for v in C}<=A
 # Induced cycle on five vertices, not a list of assumed colour constraints.
 R=A&K(C);assert len(R)==5 and all(sum(u in p for p in R)==2 for u in C)
 return B,C

def negatives(d):
 n=d['n'];E=read(d);L=list(map(tuple,d['L']));m=d['m'];g=tuple(d['bridge'])
 src=d['source_graphs'];J={int(a):b for a,b in d['map'].items()};S=list(map(tuple,d['removed']))
 assert set(J)==set(range(src[1]['n']))and len(set(J.values()))==src[1]['n']
 assert n in (25,27) and len(E)==121
 A=[set(map(tuple,z['edges']))for z in src]
 assert J[S[1][0]]==S[0][0] and g==e(S[0][1],J[S[1][1]])
 flags0=list(map(tuple,src[0]['flags']));flags1=list(map(tuple,src[1]['flags']))
 assert L==list(dict.fromkeys(flags0+[e(J[u],J[v])for u,v in flags1]))
 assert E==(A[0]-{e(*S[0])})|{e(J[u],J[v])for u,v in A[1]-{e(*S[1])}}|{g}
 F=d['fold'];M=fold_map(n,L);assert len(set(F))==m and set(F)==set(range(m))
 assert all((F[u]==F[v])==(M[u]==M[v])for u,v in combinations(range(n),2))
 X={e(F[u],F[v])for u,v in E};assert X==set(map(tuple,d['G0']))
 w=d['before'];word(w,E-{g},n);assert w[g[0]]==w[g[1]]and bits(w,L)=='1'*len(L)
 R=d['after'];assert set(R)=={''.join(t)for t in product('01',repeat=len(L))}-{'1'*len(L)}
 for k,w in R.items():word(w,E,n);assert bits(w,L)==k
 for i,I in enumerate((list(range(src[0]['n'])),[J[u]for u in range(src[1]['n'])])):
  Z=fold_map(src[i]['n'],src[i]['flags'])
  U0=[F[u]for u in I];assert all((U0[u]==U0[v])==(Z[u]==Z[v])for u,v in combinations(range(src[i]['n']),2))
  B,C=cone(A[i],U0)
  p,q=S[i];a,b=U0[p],U0[q]
  assert a!=b and a in B and b in B
  assert not any(e(U0[u],U0[v])==e(a,b)for u,v in A[i]-{e(p,q)})
 # In each arm after the matches, K7-e contributes six distinct hues
 # and forces the two nonadjacent universal slots to match. C5 needs
 # three further hues. The common root therefore forces the bridge
 # endpoints to match too. The real bridge forbids that at nine.
 word(d['folded10'],X,m,10)
 assert not clique9(m,X)
 print(f'{n}/{len(E)} native NAND{len(L)}; exact-ten all-match graph {m}/{len(X)} with no literal K9.')

if __name__=='__main__':
 for d in json.loads((P/'negative.json').read_text()):negatives(d)
