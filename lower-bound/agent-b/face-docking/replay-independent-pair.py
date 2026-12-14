"""Four old-word signatures for two disconnected degree-nine exterior sites."""
import json
from pathlib import Path
import sys
from replay import rotations, clique8
def chart(d):
    n=d["n"];E=set(map(tuple,d["edges"]));P=[set(map(tuple,p))for p in d["pages"]]
    assert len(E)==len(d["edges"]) and all(0<=u<v<n for u,v in E)
    assert len(P)==len(d["rot"])==2 and P[0]|P[1]==E and not P[0]&P[1]
    for p,r in zip(P,d["rot"]):rotations(p,r,n)
    assert not clique8(E,n) and d["status"]=="CONTROL"
    w=d["word9"];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    return E
d=json.loads(Path(sys.argv[1]).read_text())
m=d["board"]["n"];assert m==35 and d["n"]==37
B=chart(d["board"]);E=chart(d);assert len(B)==188 and len(E)==206
H=[{u for u in range(m)if (u,v)in E}for v in (35,36)]
assert list(map(len,H))==[9,9] and H==list(map(set,d["taps"]))
assert E==B|{(u,v)for v in (35,36)for u in H[v-m]}
def signature(w):
    assert len(w)==m and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in B)
    return tuple(len({w[u]for u in A})==9 for A in H)
assert signature(d["word9"][:m])==(False,False)
assert signature(d["double_block_word"])==(True,True)
for i,w in enumerate(d["separate_words"]):
    r=m+i;assert len(w)==37 and all(w[u]!=w[v]for u,v in E if v!=r)
    assert signature(w[:m])==tuple(j==i for j in range(2))
print("37/206 K8-free, pages 103+103; all four old-word block signatures")
