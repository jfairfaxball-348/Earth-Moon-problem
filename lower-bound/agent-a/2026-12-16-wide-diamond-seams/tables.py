"""Compressed seam tables for an exact four-receiver Hall count."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import sys,json
d=json.load(open(sys.argv[1]));old=json.load(open(sys.argv[2]))
E=set(map(tuple,d['edges']));core=set(map(tuple,old['edges']))
assert d['n']==33 and {e for e in E if e[1]<29}==core
assert {e for e in E if e[0]>=29}==set(combinations(range(29,32),2))|{(30,32),(31,32)}
U=[set(range(11)),{2,*range(11,19)},{12,*range(19,29)}]
assert set.union(*[{e for e in core if set(e)<=S}for S in U])|{(0,18),(11,21)}==core
K=[0,1,4,5,6,7,8];assert set(combinations(K,2))<=core
N=[tuple(j-29 for j in range(29,33)if (u,j)in E)for u in range(29)]
def key(a,b):return min(a,b),max(a,b)
def collect(block,pin,forbid,output):
    w=dict(pin);V=block-w.keys();L={u:511^forbid.get(u,0)for u in block}
    G={u:{v for v in block if key(u,v)in core}for u in block}
    T=Counter();m=[0,0,0,0]
    for u,c in pin.items():
        for v in G[u]:L[v]&=511^(1<<c)
        for j in N[u]:m[j]|=1<<c
    def run(V,p,q,r,s):
        if not V:T[tuple(w[u]for u in output)+(p,q,r,s)]+=1;return
        u=min(V,key=lambda v:(L[v].bit_count(),-len(G[v]),v))
        S=V-{u};B=G[u]&S;k=L[u]
        a,b,c,d=(j in N[u]for j in range(4))
        while k:
            t=k&-k;k^=t;w[u]=t.bit_length()-1
            Z=[v for v in B if L[v]&t]
            for v in Z:L[v]^=t
            run(S,p|t if a else p,q|t if b else q,r|t if c else r,s|t if d else s)
            for v in Z:L[v]^=t
    run(V,*m);return T
A=collect(U[0],dict(zip(K,range(7))),{},(0,2,10))
anchors=sorted({(x,y)for x,y,t,p,q,r,s in A})
C=[collect(U[2],{12:0},{21:1<<i},())for i in range(2)]
def emit(Q):
    print(len(Q))
    for I,w in sorted(Q.items()):print(*I,w)
emit(A)
print(len(anchors))
for x,y in anchors:
    print(x,y)
    emit(collect(U[1],{2:y},{18:1<<x},(11,12,13)))
for q in C:emit(q)
emit(collect(U[2],{12:0},{21:3},()))
