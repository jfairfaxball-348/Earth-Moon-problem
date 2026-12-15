"""Inputs: compact-active-core.json, compact-reader-NAND.json."""
import json,sys
from pathlib import Path
from itertools import product
import networkx as nx

s,d=(json.loads(Path(f).read_text())for f in sys.argv[1:])
P=[set(map(tuple,p))for p in s['pages']]
R=[set(map(tuple,p))for p in d['pages']]
E=set(map(tuple,d['edges']))
x=d['reader'];a,b=d['heads'];m=d['right_map']
def e(a,b):
    return tuple(sorted((a,b)))
assert s['n']==11 and d['n']==21 and len(E)==99 and [len(r)for r in R]==[49,50]
assert R[0]|R[1]==E and not R[0]&R[1]
assert all(nx.check_planarity(nx.Graph(sorted(r)))[0]for r in R)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
assert m[x]==x and x==s['reader'] and sorted(m[:x])==list(range(11,21))
assert a==s['guards'][0] and b==m[a]
assert R==[p|{e(m[u],m[v])for u,v in p}|({(a,b)} if i==0 else set())for i,p in enumerate(P)]
P0=s['ports'];K=s['guards']
N=nx.Graph(sorted(P[0]|P[1]))
assert all(N.has_edge(u,v)for i,u in enumerate(K)for v in K[i+1:])
assert all(N.has_edge(u,v)for u,v in product(K,P0))
assert len(P0)==5 and nx.is_connected(N.subgraph(P0)) and all(z==2 for _,z in N.subgraph(P0).degree())
assert set(N[x])==set(P0+K[1:])
def patterns(w=()):
    if len(w)==5:
        yield w;return
    for c in range(min(4,2+max(w,default=-1))):
        if all(c!=h or not N.has_edge(P0[i],P0[len(w)]) for i,h in enumerate(w)):
            yield from patterns(w+(c,))
def norm(w):
    t={}
    return tuple(t.setdefault(c,len(t)) for c in w)
W=list(patterns());assert sorted(len(set(w))for w in W)==[3]*5+[4]*5
C={(p,q)for p,q in product(W,repeat=2) if min(len(set(p)),len(set(q)))==3}
L=set()
for z in d['joint_lifts']:
    u,v,w=tuple(z['left']),tuple(z['right']),z['word']
    assert len(w)==21 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
    assert (u,v)==(norm(w[i]for i in P0),norm(w[m[i]]for i in P0))
    L.add((u,v))
assert L==C and len(L)==len(d['joint_lifts'])==75
# With eight hues a local C5 has exactly three (five guard hues are unavailable),
# so each x must equal its omitted guard. Their edge rejects this on both copies.
# With nine, both four-hue C5 patterns similarly force equality of b and a.
print('21/99 [49+50] exact nine, K8-free. Exactly 75 joint modes; both four-hue cycles are impossible together.')
