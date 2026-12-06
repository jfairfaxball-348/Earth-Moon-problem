"""Check the small critical-factor bookkeeping in the proof."""
from fractions import Fraction

lower={3:5,4:7,5:9,6:10}
def parts(k,m=3):
    if k==0:yield ()
    for i in range(m,k+1):
        for P in parts(k-i,i):yield (i,)+P
for universals in range(4):
    k=9-universals
    q=13-universals
    assert q<2*k-1
    feasible=[P for P in parts(k) if len(P)>=2 and sum(lower[i] for i in P)<=q]
    assert feasible==([(3,3)] if universals==3 else [])
assert (3+30+25+10)==68
assert 5*13-5-68+Fraction(3*10,7)<0
assert 5*14-5-76+Fraction(3*12,7)<0
print('small join-factor bookkeeping verified; 13-vertex exception has negative deficit')
