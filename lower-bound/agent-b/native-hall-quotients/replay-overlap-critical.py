"""Inputs: #1416 compact-reader-NAND.json, overlap graph, per-edge words."""
import json,sys,itertools as I
from pathlib import Path
import networkx as nx
s,d,z=(json.loads(Path(f).read_text())for f in sys.argv[1:])
def edge(u,v):
    return tuple(sorted((u,v)))
E=set(map(tuple,d["edges"]));P=[set(map(tuple,p))for p in d["pages"]]
assert d["n"]==20 and len(E)==98 and [len(p)for p in P]==[49,49]
assert P[0]|P[1]==E and not P[0]&P[1]
assert all(nx.check_planarity(nx.Graph(sorted(p)))[0]for p in P)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
m=d["map"]
assert d["identification"]==[3,14] and m[3]==m[14]
assert set(m)==set(range(20)) and len(m)==21
Q=[{edge(m[a],m[b])for a,b in p}for p in s["pages"]]
assert P[0]|P[1]==Q[0]|Q[1] and P[0]<=Q[0] and P[1]<=Q[1]
assert len(s["edges"])==99 and sum(edge(m[a],m[b])==edge(m[3],m[10])for a,b in s["edges"])==2
H,J=d["ports"];assert len(set(H)&set(J))==1 and H==[3,4,7,8,9]
assert J==[m[s["right_map"][u]]for u in [3,4,7,8,9]]
def norm(w):
    c={}
    return tuple(c.setdefault(x,len(c))for x in w)
L=set()
for a in d["joint_lifts"]:
    w=a["word"];h,j=tuple(a["left"]),tuple(a["right"])
    assert len(w)==20 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    assert (h,j)==(norm(w[u]for u in H),norm(w[v]for v in J))
    L.add((h,j))
assert L=={(tuple(a["left"]),tuple(a["right"]))for a in s["joint_lifts"]} and len(L)==75
# A k-colouring can lift along the quotient map to a k-colouring of the exact-nine source.
assert len(z["words"])==98 and not z["noncritical"]
for f,w in zip(d["edges"],z["words"]):
    a,b=f
    assert len(w)==20 and set(w)==set(range(8)) and w[a]==w[b]
    assert all(w[u]!=w[v]for u,v in E-{(a,b)})
assert set(v for f in E for v in f)==set(range(20))
print("20/98 exactly nine and edge-critical. All 98 edge deletions have explicit eight-colourings; all 75 joint modes survive.")
