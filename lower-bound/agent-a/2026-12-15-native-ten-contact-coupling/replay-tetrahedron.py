from itertools import combinations,product
from pathlib import Path
from runpy import run_path
import json
root=Path(__file__).parent
faces=run_path(str(root/'replay-pair.py'))['faces']
read=lambda name:json.loads((root/name).read_text())
p=read('cross-factor-triangle.json');g=read('cross-factor-tetrahedron.json')
n,k=g['n'],p['n']-3
P=[set(map(tuple,q))for q in p['pages']]
Q=[set(map(tuple,q))for q in g['pages']]
A=set(map(tuple,g['edges']));assert len(g['edges'])==len(A)
assert n==45 and len(A)==236 and tuple(map(len,Q))==(115,121) and g['status']=='CONTROL'
assert Q[0].isdisjoint(Q[1]) and Q[0]|Q[1]==A
assert all(0<=a<b<n for a,b in A)
e,j=g['extra_transfer'];assert (e,j)==([31,35],0)
P[j].remove(tuple(e));P[1-j].add(tuple(e))
for u,v,r in zip(P,Q,g['rot']):
    assert {e for e in v if e[1]<44}==u
    faces(n,v,r)
assert g['tour'][:3]==p['tour'] and tuple(g['tour'][3])==(11,21,22,28,31,35)
V=list(range(k,n))
C=set(combinations(V,2))
assert C<=Q[0]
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
assert all(M==L[0]and len(M)==3 for M in L)
def lifts(C,L):
    return sum(all(w[u-k]!=w[v-k]for u,v in C)for w in product(*L))
assert lifts(C,L)==0 and all(lifts(C-{e},L)==6 for e in C)
assert lifts({e for e in C if e[1]<44},L[:3])==6
print('45/236 [115+121] with slack 22; the old triangle has 6 lifts, the K4 has none, all 6 essential comparisons.')
