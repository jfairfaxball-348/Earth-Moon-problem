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
d=D['compact'];F,e=get(d);assert d['n']==15 and len(F)==66
S={w for w in partitions(6)if all(w[u]!=w[v]for u,v in F if v<6)}
P=projection(F);B=projection(F-{e})
lost={tuple(map(int,w))for w in ['012012','012021','012312','012321']}
assert len(S)==17 and S-P==lost and len(P)==13
assert len(B)==17 and S==B
assert {(1,2),(4,5)}<=F
assert P=={w for w in S if {w[1],w[2]}!={w[4],w[5]}}
U=set(range(8,15));assert set(combinations(sorted(U),2))<=F
assert all(u<6 or u>=8 or v<8 for u,v in F)
for w in lost:
    missing=[{w[u]for u in range(6)if edge(u,v)in F}for v in sorted(U)]
    assert any(len(set.intersection(*Q))>=10-len(Q) for k in range(1,8)for Q in combinations(missing,k))
print('15/66: same physical K7, a single held edge, exact 17 -> 13 port patterns')
# The compared endpoints are genuinely separate; any one cross-merge creates K9.
for (u,v) in ((1,4),(1,5),(2,4),(2,5)):
    assert edge(u,v) not in F
    Q={edge(u if x==v else x,u if y==v else y)for x,y in F}
    assert set(combinations(sorted(U|{u,3}),2))<=Q
print('Each one-endpoint cross-identification creates a literal K9')
