"""No solver or planarity library needed. Validates literal rotations, cuts and colour words."""
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path
import json

E=lambda a,b:tuple(sorted((a,b)))
def comps(G,V):
    R=set(V)
    while R:
        todo=[R.pop()];C=todo.copy()
        for x in todo:
            for y in G.get(x,()):
                if y in R:R.remove(y);todo.append(y);C.append(y)
        yield C

def verify_rotation(n,P,R):
    assert len(R)==n and all(len(A)==len(set(A)) for A in R)
    D={(a,b)for a in range(n)for b in R[a]}
    assert all(a!=b and 0<=b<n and (b,a) in D for a,b in D)
    assert {E(a,b)for a,b in D}==P
    T={};F=Counter()
    for C in comps(dict(enumerate(R)),range(n)):T.update((v,C[0])for v in C)
    seen=set()
    for a,b in sorted(D):
        if (a,b)in seen:continue
        F[T[a]]+=1;x,y=a,b
        while (x,y)not in seen:
            seen.add((x,y));x,y=y,R[y][R[y].index(x)-1]
        assert (x,y)==(a,b)
    for C in comps(dict(enumerate(R)),range(n)):
        m=sum(len(R[v])for v in C)//2
        assert len(C)-m+max(1,F[C[0]])==2

def pages(B):
    n=B['n'];Q=[{tuple(q)for q in p}for p in B['pages']]
    assert not Q[0]&Q[1]
    for p,r in zip(Q,B['rot']):verify_rotation(n,p,r)
    return Q

GATES=[(set(range(5,15)),1,0,2),(set(range(15,25)),2,1,3),(set(range(25,35)),4,0,3)]
def K(V):return set(combinations(sorted(V),2))
def comp(P,allowed,a):
    L={u:set()for u in allowed}
    for x,y in P:
        if {x,y}<=allowed:L[x].add(y);L[y].add(x)
    return next(set(S)for S in comps(L,allowed)if a in S)
def check_profile(P,remap,n):
    V=set(range(n));rim={remap[x]for x in range(5)};out=[]
    for W,A,B,C in GATES:
        H={remap[u]for u in W};a,b,c=[remap[x]for x in (A,B,C)]
        if rim&H:continue
        old=V-H-{a}
        result=[(comp(p,old,b),comp(p,old,c))for p in P]
        cut=[g for g,(a,b) in enumerate(result)if a!=b]
        assert cut
        out.append(([B,C],cut))
    return out
def mode_proof(P):
    F=set.union(*P);rim=set(range(5))
    assert F&K(rim)=={(0,1),(1,2),(2,3),(0,4),(1,4),(2,4),(3,4)}
    for W,a,b,c in GATES:
        H=F&K(W);C={x for x in W if sum(x in q for q in H)==9}
        assert len(C)==5 and K(C)<=H
        cycle=W-C;assert len(cycle)==5
        E0={f for f in H if set(f)<=cycle}
        A0={v:{u for u in cycle if E(u,v)in E0}for v in cycle}
        assert len(list(comps(A0,cycle)))==1 and all(len(q)==2 for q in A0.values())
        assert {E(x,y)for x,y in product(C,cycle)}<=H
        assert E(a,b)in F and E(a,c)in F
        for x in W:assert E(a,x)in F and (E(b,x)in F or E(c,x)in F)
    # Each H needs eight colours. Equal b,c would exclude two,
    # proving those three previously missing pairs are all unequal.
def word(G,n,w,rim):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in set.union(*G))
    assert len({w[u]for u in rim})==5
def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for i,B in enumerate(D['triple']):
        P=pages(B);mode_proof(P);word(P,35,B['word'],range(5))
        assert check_profile(P,{j:j for j in range(35)},35)==[([0,2],[1]),([1,3],[0]),([0,3],[0,1])]
    for C in D['contact_controls']:
        P=pages(D['triple'][C['source']]);Q=pages(C)
        assert all(Q[g]==P[g]|{tuple(f)for f in C['add'][g]}for g in (0,1))
        assert len(set.union(*Q))==193
        word(Q,35,C['word9'],range(5))
    B=D['folded'];j=B['source'];assert j==1
    T=pages(D['triple'][j]);Q=pages(B);Z={v:u for u,M in enumerate(B['old_label_map'])for v in M}
    assert set(Z)==set(range(35)) and len(set(Z.values()))==34 and Z[0]==Z[32]
    C=[{E(Z[a],Z[b])for a,b in p}for p in T]
    C[1]-=C[0]
    assert B['added']==[[1,[[1],[26]]],[0,[[2],[30]]]]
    C[1].add(E(Z[1],Z[26]));C[0].add(E(Z[2],Z[30]))
    assert C==Q and len(set.union(*Q))==185
    # Both rotations and proper nine check the new graph independently.
    word(Q,34,B['word9'],[Z[i]for i in range(5)])
    F=[{(a,b)for a,b in p if (a,b) not in (E(Z[1],Z[26]),E(Z[2],Z[30]))}for p in Q]
    assert len(set.union(*F))==183
    assert check_profile(Q,Z,34)==[([0,2],[1]),([1,3],[0])]
    r={Z[u]for u in range(5)}
    for i,B1 in enumerate(D['folded_targets']):
        c=set(range(34,39));assert set(B1['new_body'])==c
        P=Q if i else F;T=set.union(*P)|K(c)|{E(x,y)for x,y in product(r,c)}
        assert T=={tuple(z)for z in B1['edges']} and len(T)==218+2*i
        # Five old forced distinct hues leave only four for the new K5.
        w=B1['word10'];assert len(w)==39 and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in T)
    print('Verified native 34/183 overlap, 34/185 overlap-plus-two-contacts, and two 35/193 controls.')
if __name__=='__main__':main()
