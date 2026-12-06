"""Audit the numerical credit thresholds, independent of any solver."""
from fractions import Fraction
from math import ceil

def least_edges(q):
    return ceil(Fraction(18*q-10,8))
def refund(q,max_group=None):
    # Recurrence over disjoint group sizes; each eligible group returns
    # at most min(3,size-4) units. Unused old labels are permitted.
    B=[0]*(q+1)
    for n in range(1,q+1):
        B[n]=max([B[n-1]]+[B[n-s]+min(3,s-4) for s in range(5,min(n,max_group or q)+1)])
    return B[q]
for q in range(9,13):
    r=refund(q,q-5)
    assert r=={9:0,10:2,11:3,12:4}[q]
    assert least_edges(q)>9+q+r
    print(q,least_edges(q),r)
assert Fraction(23*13-287,28)>0
for q in range(13,100):
    assert least_edges(q)>9+q+refund(q)
print('numerical bounds verified')
