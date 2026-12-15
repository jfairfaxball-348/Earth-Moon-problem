"""Check the rank-seven fresh outlet and all four row-rank lifts."""
from itertools import combinations
import json,sys
A,B=[json.load(open(p))for p in sys.argv[1:3]]
for key in ('n','edges','pages','rot','word9','status','live_modes'):
    assert A[key]==B[key]
E=set(map(tuple,B['edges']))
D=B['rank_seven'];v=D['reader'];K=D['guards'];R=D['rim'];x,y=D['hole']
def e(a,b):return tuple(sorted((a,b)))
assert len(set(K+R))==10 and len(K)==len(R)==5 and x in K and y in K
assert set([7,0,8])<=set(K+R)
assert {e(v,u)for u in K+R}<=E
assert {a for a in E if set(a)<=set(K+R)}==({e(a,b)for a,b in combinations(K,2)}-{e(x,y)})|{e(a,b)for a in K for b in R}|{e(a,b)for a,b in zip(R,R[1:]+R[:1])}
assert set(D['row_witnesses'])=={'0,7','0,8','4,7','4,8'}
for k,w in D['row_witnesses'].items():
    h,r=map(int,k.split(','))
    assert len(w)==38 and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in E)
    assert [w[u]for u in (7,0,8,33,5)]==[0,1,2,3,h]
    assert len({w[u]for u in K+R})==r
print('Literal (K5 minus edge) join C5 has exact rank seven, clique six; all four joint lifts checked.')
