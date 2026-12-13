"""Replay a native, surviving-core mount and exact five-alias projections."""
from pathlib import Path
from itertools import product,combinations
import json
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('host.json').read_text())
def fine(w,F,n):
    assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
def rank(d):
    F={edge(*e)for e in d['edges']};n=d['n'];K=d['clique'];assert len(K)==8 and set(combinations(sorted(K),2))<=F
    fine(d['word'],F,n);N=[set()for _ in range(n)]
    for u,v in F:N[u].add(v);N[v].add(u)
    C=[255]*n;T=set(range(n))-set(K)
    for j,v in enumerate(K):
        C[v]=0
        for u in N[v]:C[u]&=~(1<<j)
    def solve():
        if not T:return True
        u=min(T,key=lambda v:(C[v].bit_count(),-len(N[v]),v));z=C[u]
        if not z:return False
        T.remove(u)
        while z:
            q=z&-z;z^=q;A=[]
            for v in N[u]&T:
                if C[v]&q:C[v]^=q;A.append(v)
            if solve():return True
            for v in A:C[v]^=q
        T.add(u);return False
    assert not solve()
    return F
P=verify_pages(D);F=P[0]|P[1];n=D['n'];e=tuple(D['held']);h=D['held_page']
assert n==119 and len(F)==663 and e in P[h] and min(sum(u in q for q in F)for u in range(n))>=9
fine(D['word9'],F,n);fine(D['before'],F-{e},n);assert D['before'][e[0]]==D['before'][e[1]]
w=D['oldword'];m=len(w);assert m==107
S={tuple(q)for Q in D['source']['pages']for q in Q};assert S=={q for q in F if q[1]<m} and len(S)==590
assert rank(D['rank_donor'])<=S
fine(w,S,m)
t=D['details']['tile'];L,R=D['details']['boundaries'];A=D['ids'];U=D['private']
assert A==list(range(m,m+5)) and U==list(range(m+5,m+12))
assert tuple(L[1:4])==tuple(A[:3]) and tuple(R[1:3])==tuple(A[3:])
T={edge(q,v)for Q in [L[:5],R[:4]]for q,v in zip(Q,Q[1:])}
M=dict(zip(range(11),L+R,strict=True))|dict(zip(range(11,18),U,strict=True))
assert e==edge(*(M[u]for u in t['held']))
T|={edge(M[u],M[v])for Q in t['pages']for u,v in Q}
G=S|T;assert len(G)==len(S)+49 and G<=F
assert {q for q in F if q[0]in U or q[1]in U}=={q for q in G if q[0]in U or q[1]in U}
def count(E):
    L=[set(range(9))-{w[u]for u in range(m)if edge(u,v)in E}for v in A]
    O=[(u-m,v-m)for u,v in E if u in A and v in A]
    K=[{u for u in range(m+5)if edge(u,v)in E}for v in U]
    k=0
    for r in product(*L):
        if any(r[u]==r[v]for u,v in O):continue
        W=w+list(r)
        P=[{W[i]for i in J}for J in K]
        if any(len(Q)!=3 or Q!=P[0]for Q in P):k+=1
    # Each observer list has at least six colours. Hall fails for K7
    # exactly if the seven lists are all the same six-set.
    return k
assert count(G)==D['initial_extensions']==25934
assert count(F)==D['remaining']==489
print('native 119/663 full nine-core with held edge; 25934 -> 489 actual alias extensions on the frozen old donor word')

C=json.loads(Path(__file__).with_name('closures.json').read_text())
donor=rank(D['rank_donor'])
base_obs={q for q in F if q[1] in U}
def check_child(d,reference,ne):
    PP=verify_pages(d);FF=PP[0]|PP[1]
    assert d['n']==n and len(FF)==ne and d['held']==list(e) and d['held_page']==h and e in PP[h]
    assert min(sum(u in q for q in FF)for u in range(n))>=9 and donor<=FF
    assert {q for q in FF if q[1] in U}==base_obs
    assert all(v<m for u,v in reference-FF)
    assert all(u<m and v in A for u,v in FF-reference)
    fine(d['word9'],FF,n);fine(d['before'],FF-{e},n)
    assert d['before'][e[0]]==d['before'][e[1]] and d['before'][:m]==w
    assert count(FF)==0
    return FF
F1=check_child(C['full_first'],F,657)
assert C['full_first']['remaining']==0
p=C['partial_second'];F2=check_child(p,F1,659)
fine(p['second_before'],F2-{e},n)
assert p['second_before'][e[0]]==p['second_before'][e[1]]
w=p['second_old_word']
assert p['second_before'][:m]==w and w!=D['oldword']
assert count(F1)==38 and count(F2)==p['second_remaining']==9
print('native 119/657 excludes every nine-colour extension of the first complete old word; native 119/659 keeps that exclusion and narrows a second word from 38 to 9 alias assignments')
