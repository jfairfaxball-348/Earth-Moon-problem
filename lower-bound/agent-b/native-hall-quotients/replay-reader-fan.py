"""Inputs: compact-active-reader.json, compact-active-core.json, reader-triangle.json."""
from itertools import product,combinations
import json,sys
from pathlib import Path
import networkx as nx

a,b,g=(json.loads(Path(f).read_text())for f in sys.argv[1:])
M=g["maps"];n=g["n"];x=b["reader"];p=b["guards"][0];S=b["source_labels"]
assert len(M)==3 and n==31 and all(len(m)==11 for m in M)
X=M[0][x];assert set(M[i][x]for i in range(3))=={X}
assert all(set(u)&set(v)=={X} for u,v in combinations(M,2))
E=set(map(tuple,g["edges"]));Q=[set(map(tuple,p))for p in g["pages"]]
def e(u,v):return tuple(sorted((u,v)))
B={e(i[p],j[p])for i,j in combinations(M,2)}
assert len(B)==3 and B==set(map(tuple,g["bridge"]))
for j in (0,1):
    R={e(m[u],m[v])for m in M for u,v in b["pages"][j]}
    assert R | (B if j==0 else set())==Q[j]
assert Q[0]|Q[1]==E and not Q[0]&Q[1] and len(E)==150 and list(map(len,Q))==[75,75]
assert all(nx.check_planarity(nx.Graph(sorted(q)))[0]for q in Q)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
U=set(map(tuple,b["edges"]))
K=b["guards"];C=b["ports"];assert len(K)==len(C)==5
assert {e(u,v)for u,v in combinations(K,2)}<U
assert {e(u,v)for u,v in product(K,C)}<U
W=nx.Graph([q for q in U if set(q)<=set(C)])
assert len(W)==5 and nx.is_connected(W) and set(dict(W.degree()).values())=={2}
assert {v for v in range(11) if e(x,v)in U}==set(K[1:]+C)
L={}
for z in a["pattern_lifts"]:
    w=[z["word"][i]for i in S];assert all(w[u]!=w[v]for u,v in U) and w[x]==z["receiver"]
    L[tuple(z["pattern"]),z["receiver"]]=w
T=sorted({p for p,c in L});assert [len(set(v))for v in sorted(T,key=lambda x:len(set(x)))]==[3]*5+[4]*5
cnt=0;word=None
for patterns in product(T,repeat=3):
    major=[i for i,v in enumerate(patterns)if len(set(v))==4]
    if len(major)>1:continue
    r=major[0] if major else 0
    h=iter([1,2]);v={}
    for i,w in enumerate(patterns):
        if i==r:f=L[w,0]
        else:
            t=next(h)
            # Source uses 8 at the reader, 0 at the omitted guard. Map to 0,t.
            perm=dict(zip([8,0]+list(range(1,8)), [0,t]+[u for u in range(1,9)if u!=t]))
            f=[perm[k]for k in L[w,8]]
        for j,c in enumerate(f):
            j=M[i][j];assert j not in v or v[j]==c;v[j]=c
    w=[v[i]for i in range(n)]
    assert set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    if word is None:word=w
    cnt+=1
assert cnt==500
assert g["word9"]==word and g["status"]=="CONTROL"
# With eight available colours each arm forces the omitted guard to match X,
# and the guard triangle rejects it. At nine at most one arm can use four cycle hues.
print("31/150 [75+75] exact nine, K8-free; 500 joint modes (at most one four-hue cycle).")
