"""Exhaust all old-body colour words and all single-contact palettes."""
from itertools import combinations,product
S={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
def norm(w):
 D={h:i for i,h in enumerate(dict.fromkeys(w))}
 return tuple(D[h]+5 for h in w)
W={tuple(range(5))+norm(w)for w in product(range(4),repeat=7)if all(w[u]!=w[v]for u,v in S)}
assert len(W)==16 and all(len(set(w))==9 for w in W)
C=tuple(combinations(range(12),9))+tuple(combinations(range(12),10))
sizes=[sum(len({w[v]for v in B})==9 for w in W)for B in C]
assert max(sizes)<len(W)
print('Moser old words:',len(W),'contact choices:',len(C),'most words excluded by one reference:',max(sizes))
