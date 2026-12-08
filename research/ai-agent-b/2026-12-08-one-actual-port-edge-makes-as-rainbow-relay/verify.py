import itertools as it,json
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def es(x):return {tuple(f)for f in x}
def K(U):return set(it.combinations(sorted(U),2))
def pent(U,E,k):
 A={v for v in U if sum(v in f for f in E)==len(U)-1};C=U-A;L=E&K(C)
 assert len(A)==k and len(C)==5 and all(sum(v in f for f in L)==2 for v in C)
 assert E==K(A)|L|{e(a,v)for a,v in it.product(A,C)}
def sheet(n,E,W):
 assert len(W)==n and all(len(L)==len(set(L))and all(0<=v<n and u!=v and u in W[v]for v in L)for u,L in enumerate(W))
 A={(u,v)for u,L in enumerate(W)for v in L};assert {e(u,v)for u,v in A}==E
 f=sum(not L for L in W)
 while A:
  u,v=start=min(A)
  while (u,v)in A:
   A.remove((u,v));L=W[v];u,v=v,L[(L.index(u)+1)%len(L)]
  assert (u,v)==start;f+=1
 U=set(range(n));c=0
 while U:
  T=[U.pop()];c+=1
  while T:
   for v in set(W[T.pop()])&U:U.remove(v);T.append(v)
 assert n-len(E)+f==2*c

X=json.loads(Path(__file__).with_name('actual-rainbow-relay-21-108.json').read_text())
R=X['body'];h=R['guard'];A=set(R['cap']);B=es(R['root']);T=set(A);pent(A,B,5)
for t in R['trace']:
 u,v=t['removed'];K0=set(t['new'])-{h};x,y=t['new'][:2]
 assert u==x and K0&T=={u}and len(K0)==8 and e(u,v)in B and e(v,y)==tuple(t['bridge'])
 B=(B-{e(u,v)})|(K(K0)-{e(u,y)})|{e(v,y)}
 T|=K0
 # The fresh missing K8 edge and the old removed edge must
 # both match in seven; the stitched bridge forbids this.
H=T|{h};Q=B|{e(h,v)for v in T}

a=X['source']; q,u,c=a['ports']; n=X['n']; assert n==21
E=es(a['edges']); old=list(map(es,a['pages']))
assert len(E)==107 and old[0]|old[1]==E and not old[0]&old[1]
assert not E&K({q,u,c})
assert H==set(range(n))-{q,u,c} and E&K(H)==Q
assert all(e(c,v) in E or {e(q,v),e(u,v)}<=E for v in H)
M={int(v):w for v,w in X['relabel'].items()}
assert set(M)==set(M.values())==set(range(n))
assert [M[v] for v in (q,u,c)]==X['ports']==[0,1,2]
P=[es(X['edges_part1']),es(X['edges_part2'])]
assert P[0]=={e(M[v],M[w]) for v,w in old[0]}|{(0,1)}
assert P[1]=={e(M[v],M[w]) for v,w in old[1]}
assert not P[0]&P[1] and P[0]|P[1]==es(X['edges']) and len(P[0]|P[1])==108
for page,rot in zip(P,X['rotations'],strict=True):sheet(n,page,rot)
w=X['nine'];assert len(w)==n and all(isinstance(c,int) and 0<=c<9 for c in w)
assert all(w[v]!=w[z] for v,z in P[0]|P[1])
# If either q or u shares c's hue then every body vertex avoids
# that hue, contrary to the rank-nine body proved above.
# q and u are explicitly adjacent, proving all three distinct.
print('Verified 21/108, page edges',list(map(len,P)),', proper nine word and forced rainbow ports',X['ports'])
