"""Standalone check of the two-role overlap; no graph solver required."""
import json,gzip,sys,itertools as I
def e(u,v):return tuple(sorted((u,v)))
def K(S):return set(I.combinations(sorted(S),2))
def words(n,E,k):
 A=[set()for _ in range(n)]
 for u,v in E:A[u].add(v);A[v].add(u)
 W=[-1]*n
 def rec(U,k0):
  if not U:yield tuple(W);return
  M={u:{W[v]for v in A[u]if W[v]>=0}for u in U}
  u=max(U,key=lambda u:(len(M[u]),len(A[u]),u))
  for c in range(min(k,k0+1)):
   if c in M[u]:continue
   W[u]=c;yield from rec(U-{u},max(k0,c+1))
  W[u]=-1
 return rec(set(range(n)),0)
def verify(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=d['positive'];S=set(map(tuple,P['edges']));m=P['n']
 assert E&K(range(m))==S
 F=list(map(tuple,P['flags']));G=set(P['groups']);assert {a for a,b in F}==G and K(G)<=E
 pw=0
 for w in words(m,S,9):
  assert len({a for a,b in F if w[a]==w[b]})>=2
  pw+=1
 assert pw
 H=set(d['body_sites']);U=set(d['shared']);assert len(H)==8 and len(U)==2
 assert H&set(range(m))==U and K(H)<=E
 assert all(e(u,g)in E for u,g in I.product(U,G))
 for v in H-U:
  for a,b in F:assert e(a,v)in E or e(b,v)in E
 T=d['independent_triple'];assert len(set(T))==3 and not E&K(T)
 w=d['word10'];assert len(w)==n and all(0<=c<10 for c in w)and all(w[a]!=w[b]for a,b in E)
 # Two matching rows use different colours, neither allowed on the K8:
 # on shared sites via the actual detector edges, elsewhere via coverage.
 # So every proper colouring needs at least 8+2 colours.
 assert next(words(n,E,9),None) is None
 print(f'{n}/{len(E)} exact ten; shared labels {sorted(U)}; independent triple {T}; planar split not certified')
if __name__=='__main__':
 for d in json.load(gzip.open(sys.argv[1],'rt')):verify(d)
