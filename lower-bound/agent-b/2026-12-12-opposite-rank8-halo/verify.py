"""Replay all layers and the exact local/three-halo palette constraints."""
from itertools import combinations,product
from pathlib import Path
import json
from exact import can_colour
from rotation_replay import verify_pages,edge
K=lambda S:set(combinations(sorted(S),2))
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
def colour(n,F,w,k=9):
    assert len(w)==n and all(type(c) is int and 0<=c<k for c in w)
    assert all(w[u]!=w[v]for u,v in F)
def local(d):
    P=verify_pages(d);F=P[0]|P[1];B=set(range(10));A=set(range(5));rim=list(range(5,10))
    assert d['n']==12 and F&K(B)==K(A)|{edge(a,b)for a,b in product(A,rim)}|{edge(rim[i],rim[(i+1)%5])for i in range(5)}
    # The actual K5 join C5 needs at least eight colours.
    assert (10,11) not in F
    holes=[set(H)for H in d['holes']]
    assert holes[0].isdisjoint(holes[1])
    for h in (0,1):
        u=10+h
        assert all(u not in e for e in P[h^1])
        assert {e for e in F if u in e}=={edge(v,u)for v in B-holes[h]}
    L=[(10,11)]+[(v,10+h)for h in (0,1)for v in sorted(holes[h])]
    assert list(map(tuple,d['marks']))==L
    observed=set()
    for k,w in d['tests']:
        colour(12,F,w)
        assert tuple(int(w[a]==w[b])for a,b in L)==tuple(k)
        observed.add(tuple(k))
    assert observed=={m for m in product((0,1),repeat=len(L))if can_colour(12,F,L,m)}
    assert all((not any(k[1:]))if k[0]else any(k[1:])for k in observed)
    for p in (0,1):
        Q=[O|({(10,11)}if p==h else set())for h,O in enumerate(P)]
        verify_pages(dict(n=12,pages=Q,rot=d['reserve_rotations'][p]))
    print('native positive halo',12,len(F),'exact modes:',len(observed),'hole sizes:',*[len(H)for H in holes])
    return P,F
local_data=[local(d)for d in D['local']]
hosts=[verify_pages(d)for d in D['hosts']]
def mount(d,PP):
    P=verify_pages(d);F=P[0]|P[1];Z={int(u):v for u,v in d['map'].items()};Q=hosts[d['source']]
    assert len(set(Z.values()))==len(Z)
    assert [set(Q[h])|{edge(Z[a],Z[b])for a,b in PP[h]}|({tuple(d['anchors'])}if d.get('reserve_page')==h else set())for h in (0,1)]==P
    colour(d['n'],F,d['word9'])
    r=tuple(d['anchors']);assert r in F
    if 'equal_before' in d:
        w=d['equal_before'];colour(d['n'],F-{r},w);assert w[r[0]]==w[r[1]]
    print('native mounted',d['n'],len(F),'proper nine; reserved edge' if 'equal_before'in d else 'proper nine')
for d in D['mounted']:mount(d,local_data[d['local']][0])
t=D['triple'];p=verify_pages(t);F=p[0]|p[1];i=t['halo'];Q,_=local_data[i]
assert t['n']==32
Ls=[{int(a):b for a,b in M.items()}for M in t['maps']]
assert all(M[10]==0 and M[11]==1 and set(M)==set(range(12)) and len(set(M.values()))==12 for M in Ls)
assert set().union(*(set(M.values())for M in Ls))==set(range(32))
x,=D['local'][i]['holes'][0];X=[M[x]for M in Ls]
assert t['outputs']==X and (x,11) in Q[1]
B=[[M[z]for z in D['local'][i]['holes'][1]]for M in Ls]
assert [set(t)for t in B]==list(map(set,t['b_choices']))
r=tuple(t['reserve']);assert r==(0,1)
assert [{edge(M[u],M[v])for M in Ls for u,v in Q[h]}|({r}if h==0 else K(X))for h in (0,1)]==p
expected={m for m in product(((1,0),(0,1),(1,1)),repeat=3)if sum(a for a,b in m)<=1}
got=set()
for flags,w in t['exact_modes']:
    colour(32,F,w)
    assert tuple(map(tuple,flags))==tuple((int(w[x]==w[0]),int(any(w[z]==w[1]for z in U)))for x,U in zip(X,B))
    got.add(tuple(map(tuple,flags)))
assert got==expected
# Each body needs an anchor-colour return; the real triangle allows at
# most one copy of anchor 0. At least two disjoint bodies return anchor 1.
w=t['equal_before'];colour(32,F-{r},w);assert w[0]==w[1]
print('three-halo comparison',32,len(F),len(got),'exact return modes, at least two separate anchor-1 returns')
for d in D['triple_mounts']:mount(d,p)
