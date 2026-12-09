"""Literal two-page split, two small exact side tests, and the return projection."""
import itertools as I
import json
from pathlib import Path
D=Path(__file__).resolve().parent
Q=json.loads((D/'body-26-105.json').read_text())
H=json.loads((D/'native-28-147.json').read_text())


def edge(a,b):return min(a,b),max(a,b)


def pages(g):
    E=[set(map(tuple,p))for p in g['pages']]
    assert not E[0]&E[1]
    for P,R in zip(E,g['rot']):
        unseen=set(range(len(R)))
        D0={(u,v)for u,L in enumerate(R)for v in L}
        assert len(D0)==sum(map(len,R)) and {edge(u,v)for u,v in D0}==P
        assert all((v,u)in D0 for u,v in D0)
        while unseen:
            S=[unseen.pop()]
            for u in S:
                for v in R[u]:
                    if v in unseen:unseen.remove(v);S.append(v)
            Z={(u,v)for u in S for v in R[u]};m=len(Z)//2;f=int(not Z)
            while Z:
                a,b=t=min(Z)
                while True:
                    Z.remove((a,b));L=R[b];a,b=b,L[(L.index(a)+1)%len(L)]
                    if (a,b)==t:break
                f+=1
            assert len(S)-m+f==2
    return set.union(*E)


def proper(w,E,k):
    return all(0<=c<k for c in w)and all(w[a]!=w[b]for a,b in E)


def extension(E,V,K,k):
    # Symmetry only: an actual clique K may be prescribed k-hue names 0,...,7.
    assert {edge(a,b)for a,b in I.combinations(K,2)}<=E
    N={v:set()for v in V}
    for a,b in E:N[a].add(b);N[b].add(a)
    def dfs(w,U):
        if not U:return True
        R={a:set(range(k))-{w[b]for b in N[a] if b in w}for a in U}
        a=min(U,key=lambda v:(len(R[v]),-len(N[v]&U),v))
        return any(dfs(w|{a:c},U-{a})for c in R[a])
    return dfs(dict(zip(K,range(k))),V-set(K))


E=pages(Q)
assert len(E)==105 and len(Q['word8'])==26 and proper(Q['word8'],E,8)
S={4,5}
N={a:{b if a==u else u for u,b in E if a in (u,b)}for a in range(26)}
todo=set(range(26))-S;B=[]
while todo:
    W=[todo.pop()]
    for u in W:
        for v in N[u]&todo:todo.remove(v);W.append(v)
    B.append(set(W)|S)
assert sorted(map(len,B))==[13,15]
L,R=sorted(B,key=len)
left={ed for ed in E if set(ed)<=L}|{(4,5)}
assert not extension(left,L,[4,5,8,9,10,11,12],7)
def f(a):return 4 if a==5 else a
right={edge(f(a),f(b))for a,b in E if {a,b}<=R}
assert all(a!=b for a,b in right)
assert not extension(right,R-{5},[4,13,14,16,17,18,19],7)
# A 7-colouring of the whole would require equal roots on L and
# different roots on R. Every single-site deletion does have a 7-colouring.
for a,w in enumerate(Q['deleted_words']):
    assert w[a]==-1 and all(0<=w[b]<7 for b in range(26)if b!=a)
    assert all(a in (u,v)or w[u]!=w[v]for u,v in E)

F=pages(H);assert len(H['rot'][0])==28 and len(F)==147
assert proper(H['word8'],F,8)
A,B=map(set,H['omit'])
assert F==E|{(u,26)for u in range(26)if u not in A}|{(u,27)for u in range(26)if u not in B}|{(26,27)}

# A word exists for each nonempty pair of disjoint, individually independent
# subsets (X,Y) of the two actual omission sets. Use the deletion word at
# any element of X|Y for all other body vertices (it also works on a subset).
number=0;max_activated=0
As=[set(z)for i in range(len(A)+1)for z in I.combinations(A,i)]
Bs=[set(z)for i in range(len(B)+1)for z in I.combinations(B,i)]
for X,Y in I.product(As,Bs):
    if not X|Y or X&Y or any(edge(u,v)in E for Z in (X,Y)for u,v in I.combinations(Z,2)):continue
    d=next(iter(X|Y));w=Q['deleted_words'][d].copy()+[7,8]
    for u in X:w[u]=7
    for u in Y:w[u]=8
    assert proper(w,F,9)
    assert {u for u in range(26)if w[u]==w[26]}==X
    assert {u for u in range(26)if w[u]==w[27]}==Y
    number+=1
    max_activated=max(max_activated,len(X|Y))
print("26/105 exact eight; 28/147 native exact eight, with",number,"exact nine-colour return states, width",len(A)+len(B),"maximum active",max_activated)
