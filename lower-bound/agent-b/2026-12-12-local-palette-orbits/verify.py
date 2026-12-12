"""Native whole-core additions and real changes to a local donor partition."""
from pathlib import Path
from itertools import combinations
import json
import sys
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
base=107
maps=[set(S)for S in D['maps']]
assert len(maps)==3 and all(len(S)==37 for S in maps) and set.union(*maps)==set(range(base))
B=set(map(tuple,D['ring']))
assert len(B)==590
def fine(w,F,n):
    assert len(w)==n and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in F)
def rank(d):
    F={edge(*e)for e in d['edges']};n=d['n'];K=d['clique'];assert len(K)==8 and set(combinations(sorted(K),2))<=F
    fine(d['word'],F,n);A=[set()for _ in range(n)]
    for u,v in F:A[u].add(v);A[v].add(u)
    C=[255]*n
    for j,v in enumerate(K):
        C[v]=0
        for u in A[v]:C[u]&=~(1<<j)
    T=set(range(n))-set(K)
    def rec():
        if not T:return True
        v=min(T,key=lambda u:(C[u].bit_count(),-len(A[u]),u));w=C[v]
        if not w:return False
        T.remove(v)
        while w:
            b=w&-w;w^=b;changed=[]
            for u in A[v]&T:
                if C[u]&b:changed.append(u);C[u]^=b
            if rec():return True
            for u in changed:C[u]^=b
        T.add(v);return False
    assert not rec();return F
RANK=rank(D["donor"])
def check(d):
    P=verify_pages(d);F=P[0]|P[1];n=d['n'];r=tuple(d['held'])
    assert r==(107,108) and r in P[d['held_page']] and RANK<=F
    fine(d['word9'],F,n);fine(d['before'],F-{r},n)
    assert d['before'][r[0]]==d['before'][r[1]]
    assert min(sum(v in e for e in F)for v in range(n))>=9
    return F
def rosters(G,S):
    return [sorted(v for v in range(base)if (v,u)in G)for u in S]
A=check(D['original']);P=check(D['parent']);Z=check(D['extended']);C=check(D['cut'])
assert A&set(combinations(range(base),2))==B
assert (D['parent']['n'],D['extended']['n'],len(A),len(P),len(Z),len(C))==(112,114,631,631,648,631)
assert D['original']['held_page']==D['cut']['held_page'] and D['parent']['held_page']==D['extended']['held_page']
assert Z&set(combinations(range(112),2))==P
assert (112,113)in Z
R=rosters(Z,range(112,114));assert R==D['extended']['rosters'] and all(len(A)==8 for A in R)
assert Z-P=={(v,u)for u,B0 in zip((112,113),R,strict=True)for v in B0}|{(112,113)}
w=D['extended']['rejected_prior_word'];fine(w,P,112)
L=[{w[v]for v in J}for J in R]
assert len(L[0])==8 and L[0]==L[1] # both forced to the same missing colour
cut=D['cut'];u,v=e=tuple(cut['added']);h=tuple(cut['dropped'])
assert h in A and e not in A and C==(A-{h})|{e}
assert any({u,v}<=S for S in maps)
w=cut['rejected_word'];fine(w,A,112);assert w[u]==w[v]
assert w[:base]==D['orbit_words'][2]
for w in D['orbit_words']:
    fine(w,B,base);assert all({w[u]for u in S}==set(range(9))for S in maps)
if '--orbit-input'in sys.argv:
    print(107,len(B),3,len(D['orbit_words']),2)
    for S in maps:print(len(S),*sorted(S))
    for u,v in sorted(B):print(u,v)
    for Q in (rosters(A,range(107,110)),rosters(A,range(110,112))):
        print(len(Q),len(Q[0]))
        for S in Q:print(*S)
    for w in D['orbit_words']:print(*w)
else:
    print('114/648: three native filters; the newest pair strictly removes a prior old word')
    print('112/631: native whole-core edge exchange removes the entire specified donor partition')
