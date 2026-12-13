"""Finite Moser bank filter for a real K6 of arbitrary new reference sites."""
from itertools import combinations,product
from collections import defaultdict
S={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
H=set(range(5));F=set(combinations(range(5),2))|set(product(range(5),range(5,12)))|{(i+5,j+5)for i,j in S}
def norm(w):
 D={h:i for i,h in enumerate(dict.fromkeys(w))}
 return tuple(D[h]+5 for h in w)
W=sorted({tuple(range(5))+norm(w)for w in product(range(4),repeat=7)if all(w[u]!=w[v]for u,v in S)})
C=defaultdict(list)
for T in combinations(range(12),4):
 A=tuple(frozenset(w[v]for v in T)for w in W)
 if all(len(t)==4 for t in A):C[A].append(T)
print('Always four distinct, classes',len(C),'subsets',sum(map(len,C.values())))
print('Class sizes',sorted({len(q)for q in C.values()}))
alter=[]
for V in C.values():
 if any(not set(combinations(J,2))<=F for J in V)or len(V)>1:alter.append(V)
print('Nonclique or same-signature types',len(alter))
assert len(W)==16 and len(C)==205 and not alter
for V in alter:print(V, [sorted(set(combinations(J,2))-F)for J in V])
