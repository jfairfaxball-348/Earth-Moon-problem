"""Replay a quota-to-satellite relay and every deletion of its comparison tree."""
import json
from itertools import product
from pathlib import Path
import sys
from replay import rotations, clique8, check_chain

dir=Path(__file__).resolve().parent
d=json.loads(Path(sys.argv[1]).read_text());a=json.loads((dir/d["base_file"]).read_text())
n=d["n"];m=31;E=set(map(tuple,d["edges"]));A=set(map(tuple,a["edges"]))
u,v,h=d["additional"]
assert [u,v,h]==[33,35,0] and len(A)==203 and len(E)==len(d["edges"])==204 and n==37
assert E==A|{(u,v)} and (u,v)not in A and all(0<=a<b<n for a,b in E)
P=[set(map(tuple,p))for p in d["pages"]]
assert len(P)==len(d["rot"])==2 and P[0]|P[1]==E and not P[0]&P[1] and (u,v)in P[h]
assert list(map(len,P))==[104,100] and d["status"]=="CONTROL"
for p,r in zip(P,d["rot"]):rotations(p,r,n)
assert not clique8(E,n)
host=json.loads((dir/"native-triangle.json").read_text())["host"];H=set(map(tuple,host["edges"]))
check_chain(host,H,m);assert H<=E
w=d["word9"];s=d["prior_extension"]
assert len(w)==len(s)==n and set(w)==set(s)==set(range(9))
assert all(w[a]!=w[b]for a,b in E) and all(s[a]!=s[b]for a,b in A)
L=[set(range(9))-{s[i]for i in range(m)if (i,j)in E}for j in range(m,n)]
assert L==[{7},{1,5,7},{0,5},{1},{0},{4,5}]
T={(a-m,b-m)for a,b in E if a>=m}
assert T=={(0,1),(1,2),(1,3),(2,4)}
def counts(F):
    return sum(all(w[a]!=w[b]for a,b in F)for w in product(*L))
assert counts(T)==0 and all(counts(T-{z})==2 for z in T)
assert [w for w in product(*L[:5])if all(w[a]!=w[b]for a,b in T-{(2,4)})]==[(7,5,0,1,0)]
print("37/204 104+100 exact nine; quota forces 33 to 0, four obligatory tree edges; site 36 has two hues")
