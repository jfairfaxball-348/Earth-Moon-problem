"""A Hall budget-screen using the colour histogram of a wheel centre.

Each old neighbour can be copied to two clones at most, with exactly k
boundary copies on each page in the k-sector construction. Thus any
Hall-blocking subset of q clones requires 10-q colours common to all q
neighbourhoods; their required duplicate incidences must fit in 2k.
"""
from collections import Counter

def possible_hall_deficits(colours,k):
    d=Counter(colours)
    L=[]
    for q in range(1,k+1):
       a=10-q
       eligible=sorted(max(0,q-v) for v in d.values() if 2*v>=q)
       if len(eligible)>=a and sum(eligible[:a])<=2*k:L.append(q)
    return tuple(L)

def universal_nine(colouring,v,k,pages):
    T=[{a if b==v else b for a,b in E if v in (a,b)} for E in pages]
    assert not T[0]&T[1]
    assert all(colouring[u]!=colouring[v] for u in T[0]|T[1])
    return not possible_hall_deficits([colouring[u] for u in T[0]|T[1]],k)
