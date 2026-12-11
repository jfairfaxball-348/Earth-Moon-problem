#!/usr/bin/env python3
"""Replay a quiet conditional two-outlet cell and four shared-label singleton copies."""
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import edge,verify_pages
D=Path(__file__).parent;data=json.loads((D/'drawings.json').read_text())
K=lambda U:set(combinations(sorted(U),2))

def word(d,w,E):
    assert len(w)==d['n'] and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)

base=data['base'];src=base['source'];P=verify_pages(base);E=P[0]|P[1]
U=set(range(11));a,b,h=src['heads'];t=(a,b);W=verify_pages(src)
Q=E&K(U);C={u for u in U if sum(u in e for e in Q)==10};R=U-C;rim=Q&K(R)
assert len(C)==6 and len(R)==5 and len(rim)==5 and all(sum(r in e for e in rim)==2 for r in R)
assert Q==K(C)|{edge(u,v)for u in C for v in R}|rim
assert all(P[i]=={e for e in W[i]if h not in e}for i in (0,1))
O={u for u in U if edge(h,u)in W[0]|W[1]}
assert sorted(O)==base['candidates'] and len(O)==2 and tuple(sorted(O))in E
assert all(sum(edge(x,u)in E for x in t)==(u not in O)for u in U)
j=src['solo_page'];assert not P[1-j]&{e for e in E if a in e}
assert not P[j]&{e for e in E if b in e}
for k,value in [('word_equal',True),('word_diff',False)]:
 w=base[k];word(base,w,E);assert (w[a]==w[b])==value
 if value:assert sum(w[u]==w[a]for u in O)==1
# With equal inputs, all old body sites except O avoid one hue; the body
# K6 join C5 has rank nine, and the two O sites are really adjacent.
print('native 13/59 two-outlet conditional copy')

def connected(P,a,b,S):
    A={a};queue=[a]
    for u in queue:
        for x,y in P:
            if x!=u and y!=u:continue
            r=y if x==u else x
            if r in S or r in A:continue
            A.add(r);queue.append(r)
    return b in A

for d in data['single']:
    T=verify_pages(d);Z=T[0]|T[1];q=d['output'];u,v=d['other_outputs'];z0=d['cross_owner']
    M={int(x):y for x,y in d['mapping'].items()}
    assert d['n']==23 and len(Z)==119 and len(M)==len(set(M.values()))==13
    assert set(M)==set(range(13)) and set(M.values())&set(range(13))=={a,b,q}
    assert M[a]==b and M[b]==a and O=={q,u} and {M[x]for x in O}=={q,v}
    assert all(T[j]==P[j]|{edge(M[x],M[y])for x,y in P[j]}|({edge(u,v)}if j==z0 else set())for j in (0,1))
    for k,val in [('word_equal',True),('word_diff',False)]:
        w=d[k];word(d,w,Z);assert (w[a]==w[b])==val
        if val:assert w[q]==w[a] and w[u]!=w[a] and w[v]!=w[a]
    # Equal inputs require each adjacent output pair to supply a match.
    # If the actual shared q doesn't copy, u and v would both copy it,
    # in conflict with their real edge. No logical identification of u,v.
    for w in [u,v]:assert all(not connected(Q,a,b,{q,w})for Q in T)
    print('native 23/119 forced conditional copy at',q,'genuine cuts',{q,u},{q,v})
