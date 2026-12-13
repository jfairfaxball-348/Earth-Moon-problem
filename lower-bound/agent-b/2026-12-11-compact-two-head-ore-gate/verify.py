"""Check compact native two-head Ore overlap, its reserve, and a native fold."""
from itertools import combinations,product
import json
from pathlib import Path
from rotation_replay import edge,verify_pages
def K(V):return set(combinations(sorted(V),2))
def J(U,V):return {edge(u,v)for u,v in product(U,V)}
def proper(w,n,F):
    assert len(w)==n and len(set(w))==9 and all(w[u]!=w[v]for u,v in F)
D=json.loads(Path(__file__).with_name('drawings.json').read_text())
G=D['gate'];P=verify_pages(G);F=P[0]|P[1];n=G['n'];assert n==24 and len(F)==120
left=[set(map(tuple,Q))for Q in G['left']]
right=[set(map(tuple,Q))for Q in G['right']]
assert not left[0]&left[1] and not right[0]&right[1]
old=set(range(11));f=set.union(*left)&K(old)
assert f==set.union(*right)&K(old)
A={v for v in old if all(edge(u,v) in f for u in old-{v})}
rim=sorted(old-A);assert len(A)==6 and len(rim)==5
rimedges=f&K(rim)
assert f==K(A)|J(A,rim)|rimedges
assert all(sum(v in e for e in rimedges)==2 for v in rim)
# A simple degree-two graph on five sites is a 5-cycle; hence old rank is 6+3.
x,l=G['flags'][0];x0,r=G['flags'][1];a,b=G['flags'][2];assert x==x0 and r==23
J0,J1=[{int(u):v for u,v in M.items()}for M in G['map']]
z,=[v for v in range(13)if J0[v]!=J1[v]]
assert [J0[z],J1[z]]==[a,b] and edge(a,b)in f
assert all(J0[v]==J1[v]for v in range(13)if v!=z)
y,=[v for v in range(13)if J0[v]==x and v!=z]
q,=[v for v in range(13)if J0[v]==r]
assert {x,l}=={11,12} and {y,q}=={11,12}
for L in [set.union(*left),set.union(*right)]:
    links=L-f
    assert links<=J(old,{11,12})
    assert all(sum(u in e for e in links)==1 for u in old)
assert edge(z,y)in set.union(*right)
assert all(edge(x,u)in left[i]for i,u in enumerate((a,b)))
for h,(M,u)in enumerate(zip((J0,J1),(a,b))):
    rightpart={edge(M[v],M[w])for v,w in right[h]|{edge(z,y)}}
    assert left[h]&rightpart=={edge(x,u)}
    assert P[h]==(left[h]-{edge(a,b)})|rightpart
# An 8-word on the old Ore body would force a=b in the left wing and
# then pull back to an 8-word of the right wing. Hence even the old
# body needs nine; the explicit 9-words below prove no higher rank.
def pattern(w,pairs):return ''.join(str(int(w[a]==w[b]))for a,b in pairs)
expected={'000','001','010','101'}
assert set(G['branch_words'])==expected
for k,w in G['branch_words'].items():
    proper(w,n,F);assert pattern(w,G['flags'])==k
# If x=l, all left old sites avoid a hue, so a=b.
# If x=r and a=b, each right old site also avoids that hue after pullback.
# Together these implications rule out exactly the other four patterns.
assert not any(l in e for e in P[1]) and not any(r in e for e in P[0])
B=D['reserve'];Q=verify_pages(B);F0=Q[0]|Q[1];t=edge(a,b)
assert Q[0]==P[0] and Q[1]==P[1]|{t}
assert set(B['branch_words'])=={'000','010'}
for k,w in B['branch_words'].items():
    proper(w,n,F0);assert pattern(w,G['flags'])==k
W=D['wire'];Q=verify_pages(W);F0=Q[0]|Q[1];assert W['n']==23 and len(F0)==120
M={v:l if v==r else v for v in range(n)}
assert Q==[{edge(M[u],M[v])for u,v in S}for S in P]
assert W['ports']==[x,l] and W['cut']==[a,b]
assert set(W['words'])=={'00','01'}
for k,w in W['words'].items():
    proper(w,23,F0);assert pattern(w,[W['ports'],W['cut']])==k
# The two head-agreement flags now coincide, and cannot both be true.
print('native 24/120 gate; native 24/121 real reserve; native 23/120 forced-inequality wire')
