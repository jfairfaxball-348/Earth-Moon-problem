"""Prove no pure one-guard, fully separated K7 bank split with this block architecture."""
from pathlib import Path
from itertools import combinations, product
from collections import defaultdict
import json
C=json.loads(Path(__file__).with_name('pure-guard-cuts.json').read_text())
U=set(range(5,12));P=set(combinations(sorted(U),2));i={e:j for j,e in enumerate(sorted(P))}
A={5,6};B=U-A
fixed=[{(0,1)}|{(4,x)for x in U}|set(product((0,1),A)),{(2,3)}|set(product((2,3),B))]
def edge(u,v):return tuple(sorted((u,v)))
def kuratowski(E):
    # Every cut is a simple subdivision of K5 or K3,3.
    adj=defaultdict(set)
    for u,v in E:adj[u].add(v);adj[v].add(u)
    while True:
        u=next((u for u in adj if len(adj[u])==2),None)
        if u is None:break
        a,b=sorted(adj.pop(u));assert b not in adj[a]
        adj[a].remove(u);adj[b].remove(u)
        adj[a].add(b);adj[b].add(a)
    if len(adj)==5:
        assert all(len(R)==4 for R in adj.values())
    else:
        assert len(adj)==6 and all(len(R)==3 for R in adj.values())
        u=min(adj);B=set(adj[u]);A=set(adj)-B
        assert all(adj[v]==B for v in A) and all(adj[v]==A for v in B)
cut=[set(),set()]
for h,edges in C:
    E={edge(u,v)for u,v in edges}
    assert h in (0,1) and E<=P|fixed[h]
    kuratowski(E)
    cut[h].add(sum(1<<i[e]for e in (E&P)))
def minimal(G):
    out=[]
    for k in sorted(G,key=int.bit_count):
        if not any((k&j)==j for j in out):out.append(k)
    return out
a,b=map(minimal,cut);mask=(1<<21)-1
cnt=0
for J in combinations(range(21),11):
    q=sum(1<<i for i in J);cnt+=1
    if any(q&r==r for r in a):continue
    p=mask^q
    assert any(p&r==r for r in b)
assert cnt==352716
print('All',cnt,'possible private assignments excluded by',len(a)+len(b),'validated face-colouring cuts')
