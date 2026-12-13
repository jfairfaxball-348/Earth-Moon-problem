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
for b in D['rank7']:
    F,e=get(b);assert b['n']==12 and len(F)==46
    U=set(range(5,12));A={0,1};B={2,3};g=4
    assert {(0,1),(2,3),(0,g),(1,g)}=={q for q in F if q[1]<5}
    assert {edge(u,v)for u,v in combinations(sorted(U),2)}<F
    for v in U:
        R={u for u in range(5)if edge(u,v)in F}
        assert R==(({g}|A)if v in b['side'] else ({g}|B))
    words=[w for w in partitions(5)if all(w[u]!=w[v]for u,v in F if v<5)]
    assert all(colour(12,F-{e},9,w)for w in words)
    assert {w for w in words if not colour(12,F,9,w)}=={w for w in words if {w[0],w[1]}=={w[2],w[3]}}
    print('12/46 exact unconditional edge palette mismatch; real reserve')
for b in D['rank6']:
    F,e=get(b);P=verify_pages(b);A={0,1};B={2,3};g={4,5};U=set(range(6,12))
    assert b['n']==12 and len(F)==41+int(b['guard_edge'])
    assert all(not ({2,3}&set(q))for q in P[0]) and all(not ({0,1}&set(q))for q in P[1])
    assert (0,1)in P[0] and (2,3)in P[1]
    assert {edge(u,v)for u,v in combinations(sorted(U),2)}<F
    for v in U:
        R={u for u in range(6)if edge(u,v)in F}
        assert R==(g|(A if v in b['group'] else B))
    expected={(0,1),(2,3)}|({(4,5)}if b['guard_edge']else set())
    assert {q for q in F if q[1]<6}==expected
    words=[w for w in partitions(6)if all(w[u]!=w[v]for u,v in expected)]
    assert all(colour(12,F-{e},9,w)for w in words)
    bad={w for w in words if {w[0],w[1]}=={w[2],w[3]} and len({w[0],w[1],w[4],w[5]})==4}
    assert {w for w in words if not colour(12,F,9,w)}==bad and len(bad)==2
    print('12/'+str(len(F))+' separated observed-edge supports; exactly two guarded mismatch vetoes')
