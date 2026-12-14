"""Ordering of the four terminal types is ac, ad, bc, bd."""
from itertools import combinations, product

def matrices():
    representatives=set()
    for u in product(range(4),repeat=4):
        if sum(u)!=5 or min(u[0]+u[1],u[2]+u[3],u[0]+u[2],u[1]+u[3])==0:
            continue
        # Row and column swaps, and optional transposition.
        orbit={tuple(u[i^j] for i in pi) for pi in [(0,1,2,3),(0,2,1,3)]
               for j in range(4)}
        representatives.add(max(orbit))
    return sorted(representatives)

def build(m):
    E=set(combinations(range(10),2))-{(0,1),(2,3)}
    E.update(combinations([4,5,6,10,11,12,13,14],2))
    for k,v in enumerate([i for i,c in enumerate(m) for _ in range(c)]):
        E.update([(v//2,10+k),(2+v%2,10+k)])
    return E
