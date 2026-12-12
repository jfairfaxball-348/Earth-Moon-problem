"""Independently replay three native shared-port graphs and their nine-colour projections."""
from pathlib import Path
import json
from itertools import combinations
from rotation_replay import edge,verify_pages
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def get(d):
    P=verify_pages(d);F=P[0]|P[1];e=tuple(d['held']);assert e in P[d['held_page']]
    assert d['before'][e[0]]==d['before'][e[1]]
    w=d['before'];assert len(w)==d['n'] and min(w)>=0 and max(w)<9
    assert all(w[u]!=w[v]for u,v in F-{e})
    if 'word9' in d:
        w=d['word9'];assert len(w)==d['n'] and min(w)>=0 and max(w)<9
        assert all(w[u]!=w[v]for u,v in F)
    return F,e
def partitions(n,w=()):
    if n==0:yield w
    else:
        for c in range(max(w,default=-1)+2):yield from partitions(n-1,w+(c,))
def colour(n,F,k,pinned=()):
    N=[set()for _ in range(n)]
    for u,v in F:N[u].add(v);N[v].add(u)
    if any(v<len(pinned)and pinned[u]==pinned[v]for u,v in F):return False
    A=[(1<<k)-1 for _ in range(n)];free=set(range(len(pinned),n))
    for u,c in enumerate(pinned):
        for v in N[u]&free:A[v]&=~(1<<c)
    def rec():
        if not free:return True
        u=min(free,key=lambda i:(A[i].bit_count(),-len(N[i]),i));z=A[u]
        free.remove(u)
        while z:
            q=z&-z;z^=q;t=[v for v in N[u]&free if A[v]&q]
            for v in t:A[v]^=q
            if rec():return True
            for v in t:A[v]^=q
        free.add(u);return False
    return rec()
def projection(F,k=9):
    return {w for w in partitions(6)if colour(15,F,k,w)}
def core(n,F):return min(sum(v in e for e in F)for v in range(n))
p=(0,1,2,0,1,2)
b=D['base'];F,e=get(b);assert len(F)==55 and b['n']==15
assert b['before'][:6]==list(p)
B=projection(F);Bb=projection(F-{e});assert len(Bb)==17 and Bb-B=={p} and len(B)==16
print('15/55 exact six-port gate: 16 patterns extend; only ABCABC is lost when the held edge returns')
b=D['dense'];F,e=get(b);assert b['n']==15 and len(F)==75 and core(15,F)==9
Bb=projection(F-{e});B=projection(F);assert p in Bb-B
print('15/75 full nine-core:',len(Bb),len(B),'before and after port patterns; 8-colourable:',colour(15,F,8))
b=D['mount'];F,e=get(b);assert b['n']==114 and len(F)==626 and core(114,F)>=9
Z={tuple(e)for Q in D['old_pages']for e in Q};assert len(Z)==590
cuts={tuple(e)for Q in b['cuts']for e in Q};assert len(cuts)==7 and {e for e in F if e[1]<107}==Z-cuts
d=D['rank_donor'];donor={tuple(e)for e in d['edges']};assert donor<=Z-cuts
assert sorted(donor)==sorted(map(tuple,b['protected']))
K=d['clique'];assert len(K)==8 and set(combinations(sorted(K),2))<=donor
inv={u:i for i,u in enumerate(sorted(K)+sorted(set(range(d['n']))-set(K)))}
assert not colour(d['n'],{edge(inv[u],inv[v])for u,v in donor},8,tuple(range(8)))
H=b['hex'];P=b['pent'];assert len(set(H))==6 and len(set(P))==5 and set(P)<set(H)
assert len(set(b['full_pent']))>=7 and set(P)<set(b['full_pent'])
private=set(range(107,114));assert set(combinations(sorted(private),2))<=F
for v in private:
    N={u for u in H if edge(u,v)in F}
    assert len(N)==3 and {H.index(u)%3 for u in N}=={0,1,2}
w=b['before'];assert [w[v]for v in H]==list(p)
assert [w[v]for v in P]==[0,1,0,1,2]
print('114/626 full nine-core; every old word matching ABCABC on the six actual aperture labels is excluded')
G={q for q in F if set(q)<=set(H)}
H0={w for w in partitions(6)if all(w[H.index(u)]!=w[H.index(v)]for u,v in G)}
assert len(H0)==16
K={tuple(map(int,w)):x for w,x in D['exact_mount_words'].items()}
assert set(K)==H0-{p}
for w,x in K.items():
    assert len(x)==114 and min(x)>=0 and max(x)<9
    assert all(x[u]!=x[v]for u,v in F)
    assert tuple(x[u]for u in H)==w
print('114/626 exact projection: 15 after-words and one before-only word prove 16 -> 15')
