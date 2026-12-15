"""Replay both individual folds, their joint quotient and the common outside word."""
from itertools import combinations, product
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'face-docking'))
from replay import rotations, clique8, check_chain

source,D=(json.loads(Path(f).read_text()) for f in sys.argv[1:])
G=source['reader'];n=G['n']; E=set(map(tuple,G['edges']))
P=[set(map(tuple,p))for p in G['pages']];B=[list(z)for z in D['folds']]
assert n==49 and len(E)==255 and B==[[11,23],[21,35]]
assert P[0]|P[1]==E and not P[0]&P[1]
assert {tuple(z)for p in D['parent_pages']for z in p}==E
for p,r in zip(P,G['rot']):rotations(p,r,n)
check_chain({'blocks':D['donor_blocks']},{z for z in E if z[1]<41},41)
def quotient(F,a):
    p={v:u for u,v in F}
    assert len({u for z in F for u in z})==2*len(F) and all(tuple(z)not in E for z in F)
    M={u:i for i,u in enumerate(x for x in range(n)if x not in p)}
    rho=[M[p.get(v,v)]for v in range(n)]
    R=[{tuple(sorted((rho[u],rho[v])))for u,v in p}for p in P]
    assert all(u<v for p in R for u,v in p)
    h=a['remove_from'] if 'remove_from' in a else a['duplicate_removed_from']
    R[h]-=R[0]&R[1]
    assert R==[set(map(tuple,x))for x in a['pages']]
    for p,r in zip(R,a['rot']):rotations(p,r,n-len(F))
    return R[0]|R[1],rho,list(map(len,R))
A=[quotient([f],g)for f,g in zip(B,D['single'])]
U,M,counts=quotient(B,D)
assert list(map(len,[a[0]for a in A]))==[246,246]
assert U==set(map(tuple,D['edges'])) and len(U)==237 and counts==[112,125] and D['n']==47 and D['status']=='CONTROL'
assert M==D['label_map'] and not clique8(U,47)
w=D['word9'];assert len(w)==47 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in U)
assert set(combinations([M[v]for v in range(41,48)],2))<=U
X=D['joint_words'];K=sorted({u for z in B for u in z});s=X[0]
assert len(X)==2 and all(X[0][i]==X[1][i]for i in range(n)if i not in K)
for s0,(u,v) in zip(X,B):
    assert len(s0)==n and s0[u]==s0[v] and all(s0[i]!=s0[j]for i,j in E)
L=[set(range(9))-{s[u]for u in range(n)if u not in K and tuple(sorted((u,v)))in E}for v in K]
assert L==[{0,6},{0,1},{0,8},{0}]
T=[(K.index(u),K.index(v))for u,v in E if u in K and v in K]
def ct(F):
    return sum(all(s[i]!=s[j]for i,j in T) and all(s[K.index(u)]==s[K.index(v)]for u,v in F)for s in product(*L))
assert [ct(F)for F in ([],B[:1],B[1:],B)]==[5,1,1,0]
print('47/237, 112+125: conditional double-fold counts [5,1,1,0]; proper nine survives elsewhere')
