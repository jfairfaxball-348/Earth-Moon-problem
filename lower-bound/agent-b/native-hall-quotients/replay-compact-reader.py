"""Inputs: #1411 lean-remount-core.json, then five-tap, active and stripped packets."""
import json,sys
from pathlib import Path
from itertools import combinations,product
import networkx as nx

base,five,active,small=(json.loads(Path(f).read_text())for f in sys.argv[1:5])
def check(g,n,m,p):
    E=set(map(tuple,g["edges"]));P=[set(map(tuple,z))for z in g["pages"]]
    assert (g["n"],len(E),list(map(len,P)))==(n,m,p)
    assert not P[0]&P[1] and P[0]|P[1]==E
    assert all(nx.check_planarity(nx.Graph(sorted(z)))[0]for z in P)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
    return E,P
def wcheck(w,n,E,k):
    assert len(w)==n and set(w)==set(range(k)) and all(w[a]!=w[b]for a,b in E)
def e(a,b):
    return tuple(sorted((a,b)))
B,PB=check(base,13,59,[29,30]);F,PF=check(five,14,64,[33,31])
D,PD=check(active,14,68,[34,34]);S,PS=check(small,11,49,[24,25])
K=active["guards"];C=active["ports"];x=active["reader"]
assert K==[0,1,2,5,6] and C==[3,4,7,8,9] and x==13
assert F==B|{(u,x)for u in C}
assert PF==[(PB[0]^{(1,2)})|{(u,x)for u in [4,7,8]},(PB[1]^{(1,2)})|{(u,x)for u in [3,9]}]
assert D==F|{(u,x)for u in K[1:]}
assert [z&F for z in PD]==[z^{(7,10)}for z in PF]
G=nx.Graph(sorted(D))
assert set(G[x])==set(K[1:]+C)
assert all(e(u,v)in D for u,v in combinations(K,2))
assert all(e(u,v)in D for u,v in product(C,K))
assert all(n==2 for _,n in G.subgraph(C).degree()) and nx.is_connected(G.subgraph(C))
N=small["source_labels"];assert N==sorted(K+C+[x])
assert PS==[{e(N.index(a),N.index(b))for a,b in q if a in N and b in N}for q in PD]
for g,E in [(active,D),(small,S)]:
    wcheck(g["word8"],g["n"],E,8);wcheck(g["word9"],g["n"],E,9)
wcheck(five["same_core_word"],14,F,8)
# All graphs contain K5 joined to C5, so >=5+3 hues.
def partitions(w=()):
    if len(w)==5:
        yield w;return
    for c in range(min(4,2+max(w,default=-1))):
        if all(c!=a or e(C[i],C[len(w)])not in D for i,a in enumerate(w)):
            yield from partitions(w+(c,))
W=list(partitions());assert sorted(len(set(w))for w in W)==[3]*5+[4]*5
want={(w,c)for w in W for c in ([0,8] if len(set(w))==3 else [0])}
seen=set()
for z in active["pattern_lifts"]:
    a=tuple(z["pattern"]);c=z["receiver"];w=z["word"]
    assert all(0<=i<9 for i in w) and len(w)==14 and all(w[u]!=w[v]for u,v in D)
    assert [w[u]for u in K]==list(range(5)) and [w[u]for u in C]==[5+i for i in a] and w[x]==c
    seen.add((a,c))
assert len(active["pattern_lifts"])==len(seen)==15 and seen==want
# With guard hues 0..4, ports can be normalized to 5..(4+#port hues).
# The four tapped guard hues and every used port hue are forbidden at x.
print("All three splits pass. Exact-eight compact reader: 4 port hues force x=guard0; 3 port hues leave guard0 or the spare.")
