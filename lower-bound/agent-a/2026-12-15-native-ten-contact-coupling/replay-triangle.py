from itertools import combinations,product
from pathlib import Path
from runpy import run_path
import json
root=Path(__file__).parent
faces=run_path(str(root/'replay-pair.py'))['faces']
read=lambda name:json.loads((root/name).read_text())
p=read('cross-factor-pair.json');g=read('cross-factor-triangle.json')
n,k=g['n'],p['n']-2
P=[set(map(tuple,q))for q in p['pages']]
Q=[set(map(tuple,q))for q in g['pages']]
A=set(map(tuple,g['edges']));assert len(g['edges'])==len(A)
assert n==44 and len(A)==227 and tuple(map(len,Q))==(113,114)
assert Q[0].isdisjoint(Q[1]) and Q[0]|Q[1]==A
assert all(0<=a<b<n for a,b in A)
for u,v,r in zip(P,Q,g['rot']):
    assert u<=v
    faces(n,v,r)
assert P[0]|P[1]=={e for e in A if e[1]<43}
assert g['tour'][:2]==p['tour'] and tuple(g['tour'][2])==(11,15,17,21,23,24,27,37)
V=list(range(k,n))
C=set(combinations(V,2))
assert C|{(u,v)for v,T in zip(V,g['tour'])for u in T}=={e for e in A if e[1]>=k}
N=[{v if u==a else u for u,v in A if a in (u,v)}for a in range(n)]
def clique(S,k):
    while len(S)>=k:
        a=S.pop()
        if k==1 or clique(S&N[a],k-1):return True
    return False
assert not clique(set(range(n)),8)
w=g['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in A)
h=g['blocked'];assert len(h)==k and all(h[u]!=h[v]for u,v in A if v<k)
L=[set(range(9))-{h[u]for u in T}for T in g['tour']]
assert all(M==L[0]and len(M)==2 for M in L)
def lifts(C):
    return sum(all(w[u-k]!=w[v-k]for u,v in C)for w in product(*L))
assert lifts(C)==0 and all(lifts(C-{e})==2 for e in C)
print('44/227 [113+114] with slack 25; the failed mode has two lifts after each comparison deletion.')
