"""Replay native receiver identifications and their strict host-colour cuts."""
from itertools import product
from pathlib import Path
import json
import sys
from replay import rotations, clique8, check_chain

host=json.loads(Path(__file__).with_name("native-triangle.json").read_text())["host"]
m=host["n"]; H=set(map(tuple,host["edges"]))
check_chain(host,H,m)

def layer(d):
    n=d["n"]; E=set(map(tuple,d["edges"]))
    assert d["status"]=="CONTROL" and len(E)==len(d["edges"])
    assert all(0<=u<v<n for u,v in E)
    P=[set(map(tuple,p))for p in d["pages"]]
    assert len(P)==len(d["rot"])==2 and P[0]|P[1]==E and not P[0]&P[1]
    for p,r in zip(P,d["rot"]):rotations(p,r,n)
    assert not clique8(E,n)
    w=d["word9"];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    return E

def check(d):
    old=d["base"]; A=layer(old); E=layer(d)
    N=old["n"];a,b=d["pair"]
    assert d["operation"]=="merge" and old["board_n"]==m and d["n"]==N-1
    assert 0<=a<m<=b<N and (a,b)not in A
    f=lambda u:a if u==b else u-(u>b)
    assert E=={tuple(sorted((f(u),f(v))))for u,v in A}
    assert {z for z in A if z[1]<m}==H and H<=E
    w=d["base_extension"]; assert len(w)==N and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in A)
    # The cut is not merely a violation of newly created board edges.
    assert all(w[u]!=w[v]for u,v in E if v<m)
    L=[{w[a]} if v==b else set(range(9))for v in range(m,N)]
    for u,v in A:
        if u<m<=v:L[v-m].discard(w[u])
    T=[(u-m,v-m)for u,v in A if u>=m]
    assert not any(all(s[u]!=s[v]for u,v in T) for s in product(*L))
    print(d["source_file"],(a,b),N-1,len(E),list(map(len,d["pages"])),
          "all new board edges respected; comparison still blocks original word")

if __name__=="__main__":
    for d in json.loads(Path(sys.argv[1]).read_text()):
        check(d)
