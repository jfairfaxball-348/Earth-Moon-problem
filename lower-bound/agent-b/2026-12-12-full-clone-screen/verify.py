"""A small, solver-independent replay of the necessary planar-face test."""
from itertools import combinations
from pathlib import Path
K=lambda U:set(combinations(sorted(U),2))
U=set(range(7));R=set(range(7,12))
F=(K(U)-{(0,1)})|{(u,v)for u in U for v in R}|{tuple(sorted((v,7+(v-7+1)%5)))for v in R}
A=sorted(F);assert len(A)==60
I={e:i+1 for i,e in enumerate(A)}
# The elementary path lemma in the README forces these polarities.
C=[[-I[0,u]]for u in range(7,12)]+[[I[1,u]]for u in range(7,12)]
n=len(A)
for v in range(12):
    X=[I[e]for e in A if v in e]
    for h in (0,1):
        L=[q*(1 if h else -1)for q in X]
        # In each sphere triangulation v has at least three neighbours.
        C.extend(list(z)for z in combinations(L,len(L)-2))
# The five central clique vertices are interchangeable before page assignment.
for u,v in zip(range(2,6),range(3,7)):
    for x in range(4):
        for y in range(x):
            W=[I[0,u],I[1,u],I[0,v],I[1,v]]
            C.append([-a if b else a for a,b in zip(W,[x>>1,x&1,y>>1,y&1])])
face={e:[[],[]]for e in A}
for V in combinations(range(12),3):
    Z=K(V)
    if not Z<=F:continue
    for h in (0,1):
        n+=1;t=n;choices=[I[e]*(1 if h else -1)for e in sorted(Z)]
        C.extend([-t,p]for p in choices);C.append([t]+[-p for p in choices])
        for e in Z:face[e][h].append(t)
for e in A:
    for h in (0,1):
        X=face[e][h];p=I[e]*(1 if h else -1)
        assert len(X)>=2
        # Every edge of a sphere triangulation has two distinct facial triangles.
        C.extend([-p]+[q for q in X if q!=v]for v in X)
assert n==390 and len(C)==3434
def unit_conflict(clauses,assumptions):
    W=set(assumptions)
    if any(-w in W for w in W):return True
    remaining=clauses
    while True:
        nxt=[];changed=False
        for L in remaining:
            if any(a in W for a in L):continue
            k=[a for a in L if -a not in W]
            if not k:return True
            if len(k)==1:
                W.add(k[0]);changed=True
            else:nxt.append(k)
        if not changed:return False
        remaining=nxt
count=0
L=Path(__file__).with_name('proof.drup').read_text().splitlines()
for row in L:
    if row.startswith('d '):continue
    pieces=list(map(int,row.split()));assert pieces[-1]==0
    q=pieces[:-1];assert all(0<abs(a)<=n for a in q)
    assert unit_conflict(C,[-a for a in q]),(count,row)
    C.append(q);count+=1
    if not q:break
assert count and not C[-1]
print('No pair of triangulations satisfies the polarities and face conditions; checked',count,'RUP additions.')
# Elementary larger-body example: each edge avoids one of its own K7s.
H=(K(range(8))|K({0}|set(range(8,15))))-{(0,1),(0,8)}|{(1,8)}
U={0}
while True:
    V=U|{b for a,b in H if a in U}|{a for a,b in H if b in U}
    if V==U:break
    U=V
assert len(U)==15
W=[set(v)for v in combinations(range(15),7)if K(v)<=H]
assert W and all(any(not set(e)&Q for Q in W)for e in H)
print('The sparse 15-site Hajos body satisfies the separate path criterion.')
