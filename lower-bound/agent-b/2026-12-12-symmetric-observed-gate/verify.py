"""Replay all-port glyph geometry and the exact 8-port orientation-independent relation."""
from pathlib import Path
from itertools import combinations
import json
from rotation_replay import edge,verify_pages
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def check(w,F,n,k):
    assert len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in F)
def extends(n,F,w):
    S=set(range(8,n));N={u:{v for v in range(n)if v!=u and edge(u,v)in F}for u in S}
    A={u:511^sum(1<<c for c in {w[v]for v in N[u]if v<8})for u in S}
    def walk():
        if not S:return True
        u=min(S,key=lambda v:(A[v].bit_count(),-len(N[v]),v));L=A[u]
        S.remove(u)
        while L:
            c=L&-L;L^=c;Q=[v for v in N[u]&S if A[v]&c]
            for v in Q:A[v]^=c
            if walk():return True
            for v in Q:A[v]^=c
        S.add(u);return False
    return walk()
def parts(n,w=()):
    if not n:yield w
    else:
        for c in range(max(w,default=-1)+2):yield from parts(n-1,w+(c,))
d=D['directed'];P=verify_pages(d);n=d['n'];G=P[0]|P[1];assert n==14 and len(G)==41
for h,Z in enumerate(P):
    a=d['sentinel'];assert a==n
    H=Z|{(u,a)for u in range(8)}
    Q=verify_pages(dict(n=n+1,pages=[sorted(H),[]],rot=[d['socket_rot'][h],[[]for _ in range(n+1)]]))
    assert Q[0]==H
    assert d['socket_order'][h]==d['socket_rot'][h][a]
    assert set(d['socket_order'][h])==set(range(8))
print('14/41 directed: both recorded rotations admit a cofacial test apex at all eight physical ports')
for key,m,n in [('directed',41,14),('shared',68,17)]:
    d=D[key];P=verify_pages(d);F=P[0]|P[1];assert d['n']==n and len(F)==m
    assert {(0,1),(2,3)}=={e for e in F if e[1]<8}
    assert (0,1)in P[0] and (2,3)in P[1]
    check(d['word9'],F,n,9);g=tuple(d['held']);assert g in P[d['held_page']]
    if key=='shared':
        A,B=map(set,d['cliques']);assert len(A)==len(B)==6 and len(A&B)==3 and set(g)<=A&B
        assert set(combinations(sorted(A),2))|set(combinations(sorted(B),2))<=F
    v=[(0,1,0,1,2,2,3,3)]
    if key=='shared':v.append((0,1,1,0,2,2,3,3))
    w0=[w for w in parts(8)if w[0]!=w[1]and w[2]!=w[3]]
    bad=[w for w in w0 if not extends(n,F,w)]
    expected=v+([(0,1,2,0,1,2,3,3)] if key=='shared' else [])
    assert bad==expected
    assert all(extends(n,F-{g},w)for w in bad)
    if key=='shared':
        check(d['word8'],F,n,8)
        for p,w in zip(v,d['before_both_directions'],strict=True):
            check(w,F-{g},n,9);assert tuple(w[:8])==p and w[g[0]]==w[g[1]]
    print(n,m,'normalized legal input patterns',len(w0),'exactly',len(bad),'lost by one actual edge')
w=D['weld'];P=verify_pages(w);assert len(P[0]|P[1])==80
