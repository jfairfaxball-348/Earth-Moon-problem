"""Factor the active nine-colour alignments into two real parts."""
import itertools as I
from math import factorial, comb
from verify import F, H, can_colour, edge, L, O

old={e for e in F if max(e)<16}
assert not can_colour(14,{e for e in old if max(e)<14},[],[],7)
head,mid,tip=L
h,k=head;u,v=mid;x,y=tip;s=7
assert not can_colour(16,old,[head,mid],(1,0))
def touches(edge_set,a,R):
    return any(a!=b and edge(a,b) in edge_set for b in R)
body=set(O['tail'])
assert body=={7,*range(16,23)}
assert set(I.combinations(sorted(body),2))-{tip} <= F
assert {e for e in F if max(e)>=16} == (
    {e for e in F if set(e)<=body and max(e)>=16}
    | {e for e in F if max(e)>=16 and e[0] in {h,u,v}})
assert all(touches(F,t,(h,)) and touches(F,t,mid) for t in body)
# The two bridge endpoints in the old side have distinct movable colours.
assert all(touches(old,t,head) for t in range(14))
assert edge(3,13) in old
assert all(touches(old,a,R) for a in (3,13) for R in (head,mid,(s,)))
assert {e for e in H-F}=={(3,19),(13,21)}
assert edge(19,21) in F and {19,21}<=body-{s,x,y}
# Check all residual alignments on abstract movable hue names. 0,1 are
# the colours of old sites 3,13 up to a permutation, and the two new
# cross edges forbid these particular matches at movable tail slots.
allowed=[p for p in I.permutations(range(6)) if p[0]!=0 and p[1]!=1]
assert len(allowed)==factorial(6)-2*factorial(5)+factorial(4)==504
Q={(0,0),(1,1)}
for count in range(1,4):
    for targets in I.combinations(range(6),count):
        extend={tuple(p[t] for t in targets)for p in allowed}
        wanted={w for w in I.permutations(range(6),count)if not (set(zip(targets,w))&Q)}
        assert extend==wanted
print('active alignments: 504 of 720, every permitted injection on up to three movable hues extends')
