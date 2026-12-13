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

# New mixed chain: prepare the literal rail source rank before two real joins.
D2=json.loads(Path(__file__).with_name('mixed-repair.json').read_text())
def rail_rank(D2):
    base=D2['rail_base'];P=layers(base);E=P[0]|P[1]
    ribs=[(8,9),(16,17),(24,25)];anchors={0,1}
    W=K(anchors)|K(a for a,b in ribs)|K(b for a,b in ribs)
    for a,b in ribs:
        guard=range(a-5,a);W|=K(guard)|{e(u,v) for u,v in product(guard,anchors|{a,b})}|{e(1,a),e(a,b),e(0,b)}
    Z=base['old_labels'];a,b=base['fold']
    assert set(Z)==set(range(26))-{2,10,18}and(a,b)==(9,20)
    M={v:i if i<b else a if i==b else i-1 for i,v in enumerate(Z)}
    assert E=={e(M[u],M[v])for u,v in W}and len(E)==104
    # Each attached five-clique needs one anchor/rail hue coincidence in eight.
    # Each rail triangle permits only one coincidence of its type, not three.
    cut=(8,15);assert cut in E
    tile=D2['rail_tile'];A=layers(tile);L=A[0]|A[1];u,v=tile['terminals']
    U=set(range(8));G={q for q in U if e(u,q)in L};H={q for q in U if e(v,q)in L}
    assert G|H==U and not G&H and L==K(U)|{e(u,q)for q in G}|{e(v,q)for q in H}
    N={q:22+q for q in U}|{u:cut[0],v:cut[1]}
    r=D2['rail_seed'];Q=layers(r);R=Q[0]|Q[1]
    assert R==E-{cut}|{e(N[a],N[b])for a,b in L} and (r['n'],len(R))==(30,139)
    # Old eight-colours would put both cut ends in one hue; the new K8 could not contain that hue.
    w=r['word9'];assert len(set(w))==9 and all(w[a]!=w[b]for a,b in R)
    return Q
def seam_join(A,B,d):
    M={int(k):v for k,v in d['seam']['fresh_map'].items()}
    x,y=d['seam']['old_edge'];a,b=d['seam']['fresh_edge'];p=d['seam']['sheet']
    O=layers(d);n=d['n'];nr=len(M);nl=n-nr+1
    assert e(x,y)in A[p] and M[a]==x and set(M)==set(range(nr))
    assert len(set(M.values()))==nr and set(M.values())&set(range(nl))=={x}
    C=B if e(a,b)in B[p] else B[::-1]
    assert e(a,b)in C[p]
    bridge=e(y,M[b])
    assert O==[(A[i]-{e(x,y)})|{e(M[u],M[v])for u,v in C[i]-{e(a,b)}}|({bridge}if i==p else set())for i in (0,1)]
    E=O[0]|O[1];w=d['word9'];assert len(w)==n and len(set(w))==9 and all(w[u]!=w[v]for u,v in E)
    return O
Qrail=rail_rank(D2);first,last=D2['joins']
P1=seam_join(layers(D['seed_native']),Qrail,first)
P2=seam_join(P1,Qrail,last)
G2=P2[0]|P2[1];assert (last['n'],len(G2))==(87,410)

# The two formerly saturated cones are now literally copies of the checked
# native spoke-cut wing, not merely subdivisions or unplaced abstract edges.
k=last['n']+2;T=D2['target'];Lift=es(T['edges']);local=es(T0['edges'])
for H0,gap,rm in zip((set(range(11)),{12,*range(19,29)}),((0,2),(12,21)),T['local_cuts']):
    r1,r2=rm
    h=next(u for u in rm if u in gap);v,=set(rm)-{h};x,=set(gap)-{h}
    original=(G2&K(H0))|{tuple(rm),gap}
    compact(H0,original)
    K0={u for u in H0 if sum(u in e0 for e0 in original)==10}
    C=H0-K0;assert v in C and {h,x}<=K0
    N={0:h,1:x,6:k}|dict(zip(range(2,6),sorted(K0-set(gap))))
    R0=[v]
    for i in range(4):
        a=min(q for q in C-set(R0)if e(q,R0[-1])in original);R0.append(a)
    assert e(R0[-1],v)in original
    N.update(dict(zip(range(7,12),R0)))
    assert {e(N[a],N[b])for a,b in local}==Lift&K(H0|{k})
S=tuple(T['shadows']);assert S in G2
m=T['n'];X={v:87+i for i,v in enumerate(S)}
J=set(G2)|{(u,k)for u in set(range(87))-set(S)}|{(x,k)for x in X.values()}
for a,b in G2:
    if a in X:J.add(e(b,X[a]))
    if b in X:J.add(e(a,X[b]))
assert Lift==J and (m,len(J))==(90,513)
w=T['word10'];q=T['word9_without_held'];assert len(w)==len(q)==m and len(set(w))==10 and len(set(q))==9
assert all(w[a]!=w[b]for a,b in J)and all(q[a]!=q[b]for a,b in J-{S})and q[S[0]]==q[S[1]]
# Concrete two-root separator for the 90-site diagnostic.
m0={int(v):i for v,i in first['seam']['fresh_map'].items()}
x0,y0=first['seam']['old_edge'];q0,q1=first['seam']['fresh_edge']
right=set(m0.values())|{k};left=(set(range(m))-set(m0.values()))|{x0,k}
assert left&right=={x0,k}
bridge=e(y0,m0[q1]);assert {f for f in Lift if any(v in left-right for v in f)and any(v in right-left for v in f)}=={bridge}
assert not set(S)&right
restore_right=(Lift&K(right))|{e(m0[q0],m0[q1])}
assert K({k}|{m0[i]for i in range(22,30)})<=restore_right
left_cone=(Lift&K(set(range(11))|{k}))|{e(x0,y0)}
assert left_cone==(E&K(range(11)))|{(u,k)for u in range(11)} and len(left_cone)==60
print('Verified native 87/410 mixed-seam parent and exact-ten 90/513 target. Both repaired compact cones are genuinely biplanar; the two-root obstruction is separate.')

S1=json.loads(Path(__file__).with_name('shadowed-tails.json').read_text())
H=es(S1['edges']);S=tuple(S1['shadowed']);p=tuple(S1['held_edge'])
tails={max(q['seam']['bridge']) for q in (first,last)}
assert tails==set(S1['actual_tails'])<=set(S) and len(tails)==2
assert len(S)==3 and K(S)&G2=={p}
A={v:87+i for i,v in enumerate(S)};r=90
C=set(G2)|{(u,r)for u in set(range(87))-set(S)}|{(x,r)for x in A.values()}
for u,v in G2:
    if u in A:C.add(e(v,A[u]))
    if v in A:C.add(e(u,A[v]))
assert C==H and (S1['n'],len(H))==(91,521)
w=S1['word10'];q=S1['word9_without_held']
assert len(w)==len(q)==91 and len(set(w))==10 and len(set(q))==9
assert all(w[a]!=w[b]for a,b in H)and all(q[a]!=q[b]for a,b in H-{p})and q[p[0]]==q[p[1]]
print('Verified exact-ten 91/521 revised target with both rail tails shadowed and a real essential reserve. Full geometry unverified.')
