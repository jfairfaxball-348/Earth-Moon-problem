"""Inputs: compact-active-core.json and six-port-reader-dock.json."""
from pathlib import Path
from itertools import combinations
import json,sys,networkx as nx

p,g=(json.loads(Path(f).read_text()) for f in sys.argv[1:])
E=set(map(tuple,g["edges"]));P=[set(map(tuple,q))for q in g["pages"]]
A=[set(map(tuple,q))for q in p["pages"]]
S=g["terminal_cover"]
assert S==[[4,8,10],[0,3,7]] and g["boundary"]==sorted(sum(S,[]))
assert g["n"]==12 and len(E)==55 and list(map(len,P))==[27,28]
assert P==[q|{(u,11)for u in t}for q,t in zip(A,S)]
assert E==P[0]|P[1] and not P[0]&P[1] and all(nx.check_planarity(nx.Graph(sorted(q)))[0]for q in P)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
for i in (8,9):
    w=g[f"word{i}"];assert len(w)==12 and set(w)==set(range(i)) and all(w[u]!=w[v]for u,v in E)

# RGS enumeration of all proper nine-hue partitions of the 12-site graph.
def parts(V,w=()):
    if len(w)==len(V):
        yield w;return
    for h in range(min(9,max(w,default=-1)+2)):
        if all(h!=x or tuple(sorted((V[i],V[len(w)]))) not in E for i,x in enumerate(w)):
            yield from parts(V,w+(h,))
def norm(w):
    r={}
    return tuple(r.setdefault(x,len(r))for x in w)
W=list(parts(list(range(12))));x=p["reader"];a=p["guards"][0];C=p["ports"]
for k in range(5):
    ct=0
    for T in combinations(C,k):
        V=[a,x,*T];A0={norm(w[u]for u in V)for w in W}
        B0={w for w in parts(V)if len(set(w[2:]))<=3 or w[0]==w[1]}
        assert A0==B0
        if k<4:assert B0==set(parts(V))
        ct+=len(B0)
    print(k,"cycle pins, aggregated projected patterns",ct)
print("12/55 [27+28] exact eight. Six terminals physically contacted; exact clause: four hues imply equal marked terminals.")
