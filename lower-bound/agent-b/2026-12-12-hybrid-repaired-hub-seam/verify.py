import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import verify_pages
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
def e(a,b):
 assert a!=b
 return min(a,b),max(a,b)
def K(V):return set(combinations(sorted(V),2))
def es(raw):return {tuple(f) for f in raw}
def layers(d):
 P=[es(q) for q in d['pages']]
 assert not P[0]&P[1] and verify_pages(d)==P[0]|P[1]
 return P
def compact(U,F):
 assert len(U)==11 and len(F)==50
 R=K(U)-F;V={u for p in R for u in p}
 assert len(R)==len(V)==5 and all(sum(u in p for p in R)==2 for u in V)
 # The complement of a five-cycle is a five-cycle; all other pairs are present.
def rank9_seed(d):
 E=es(d['base_pages'][0])|es(d['base_pages'][1]);V=set(range(11));compact(V,E)
 for q in d['steps']:
  P=es(q['local_pages'][0])|es(q['local_pages'][1]);U=set(range(q['local_order']))
  a,b=q['local_gap'];old=e(*q['old_edge'])
  assert old in E and e(a,b)not in P
  if len(U)==9:assert P|{e(a,b)}==K(U)
  else:compact(U,P|{e(a,b)})
  M=dict(q['new_map']);W=set(M.values())
  assert set(M)==U and len(W)==len(U)
  x,=W&V
  assert x in old and x in {M[a],M[b]}
  y,=set(old)-{x};z,={M[a],M[b]}-{x}
  assert e(y,z)==tuple(q['bridge'])
  E=(E-{old})|{e(M[u],M[v])for u,v in P}|{e(y,z)}
  V|=W
 assert V==set(range(29)) and len(E)==134 and E==es(d['edges_part1'])|es(d['edges_part2'])
 w=d['colouring9'];assert len(w)==len(V)and len(set(w))==9 and all(w[u]!=w[v]for u,v in E)
 return E
E=rank9_seed(D['seed_chromatic_source']);P=layers(D['seed_native']);assert E==P[0]|P[1]
a=D['comparison_chain'];B=layers(a);G=B[0]|B[1];M={int(u):v for u,v in a['seam']['fresh_map'].items()}
x,y=a['seam']['old_edge'];z,u=a['seam']['fresh_edge'];b=a['seam']['sheet'];h=e(y,M[u])
assert e(x,y)in E and e(z,u)in E and M[z]==x and set(M.values())&set(range(29))=={x}
assert set(M)==set(range(29)) and len(set(M.values()))==29
assert e(x,y) in P[b]
Q=P if e(z,u)in P[b] else P[::-1]
assert B==[(P[i]-{e(x,y)})|{e(M[u],M[v])for u,v in Q[i]-{e(z,u)}}|({h}if i==b else set()) for i in (0,1)]
assert (a['n'],len(G))==(57,267) and all(a['word9'][i]!=a['word9'][j]for i,j in G)
# Both former 11-site Euler-tight cone restrictions have a real second cut.
W=[
 (set(range(11)),e(x,y),{(0,2)}),
 ({M[v]for v in range(11)},e(M[z],M[u]),{e(M[0],M[2])})
]
for U,f,Z in W:
 assert f not in G and len(G&K(U))==48 and not set(f)&set.union(*map(set,Z))
d=D['target'];F=es(d['edges']);n=d['old_n'];m=d['n']
S=tuple(d['shadowed']);assert S==tuple(d['edge_to_withhold'])and tuple(sorted(S))in G
assert not (set(S)&set.union(*(x for x,_,_ in W)))
X={v:n+i for i,v in enumerate(S)};r=d['reader'];assert r==m-1 and m==n+len(S)+1
T=set(G)|{(u,r)for u in set(range(n))-set(S)}|{(z,r)for z in X.values()}
for u,v in G:
 if u in X:T.add(e(v,X[u]))
 if v in X:T.add(e(u,X[v]))
assert T==F and (m,len(F))==(60,340)
w=d['word10'];q=d['word9_without_held']
assert len(w)==len(q)==m and len(set(w))==10 and len(set(q))==9
assert all(w[u]!=w[v]for u,v in F)and all(q[u]!=q[v]for u,v in F-{S})and q[S[0]]==q[S[1]]
print('Verified native 57/267 repaired-seam parent and exact-ten 60/340 hybrid; see the labelled right-wing obstruction below.')

R={12,*range(19,29)};Fright=G&K(R)
assert len(R)==11 and len(Fright)==49 and not R&set(S)
gap=e(12,21)
assert gap not in Fright
compact(R,Fright|{gap})
V=R|{r};H=F&K(V)
assert H==Fright|{e(v,r)for v in R} and len(H)==60
# The omitted pair consists of two hubs, not two rim labels.
K0={v for v in R if sum(v in p for p in Fright|{gap})==10}
assert len(K0)==6 and set(gap)<=K0
T0=json.loads(Path(__file__).with_name('native-spoke-cut-wing.json').read_text())
Q0=layers(T0);B=Q0[0]|Q0[1];assert list(map(len,Q0))==[30,29]
Hubs=set(range(7));Rim=list(range(7,12))
Ref=K(Hubs)-{(0,1)}|{e(u,v)for u,v in product(Hubs,Rim)}|{e(u,v)for u,v in zip(Rim,Rim[1:]+Rim[:1])}
assert len(B)==59 and B==Ref-{(0,7)} and B==es(T0['edges'])
p=T0['word9'];assert len(p)==12 and len(set(p))==9 and all(p[u]!=p[v]for u,v in B)
print('Literal saturated right wing excludes the abstract 60/340 lift. Hub-spoke repair yields a native 12/59 cone.')
