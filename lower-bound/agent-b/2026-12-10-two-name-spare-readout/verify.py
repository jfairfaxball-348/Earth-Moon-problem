from itertools import combinations
from pathlib import Path
import json
from rotation import rotation, e

D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def E(d):
    P=[set(map(tuple,p))for p in d['pages']]
    assert not P[0]&P[1]
    for h,r in enumerate(d['rot']):
        assert len(r)==d['n']
        rotation(r,P[h])
    return P
def K(V):return set(combinations(sorted(V),2))
T=E(D['tile']);H=T[0]|T[1]
assert len(H)==65 and D['tile']['n']==14
R=K(range(11))-H
C={u for f in R for u in f}
assert len(R)==len(C)==5 and all(sum(u in f for f in R)==2 for u in C)
# The complement on the inherited 11 sites is C5 plus six isolated sites.
# Hence the actual induced subgraph is K6 join C5 and needs nine colours.
def check_trigger():
    B=D['tile']['clique'];N=[{u if v==j else v for u,v in H if j in (u,v)}for j in range(14)]
    assert len(set(B))==8 and K(B)<=H
    w=[-1]*14;V=sorted(set(range(14))-set(B),key=lambda j:(-len(N[j]&set(B)),j))
    for i,u in enumerate(B):w[u]=i
    def walk(j):
        if j==len(V):
            if w[11]!=w[13]:return 0
            assert w[2]==w[11]
            return 1
        x=V[j];n=0
        for c in set(range(9))-{w[u]for u in N[x]}:
            w[x]=c;n+=walk(j+1);w[x]=-1
        return n
    assert walk(0)==25
check_trigger()
P=E(D);G=P[0]|P[1];S=[set(map(tuple,p))for p in D['shell']]
assert len(G)==117 and D['n']==24 and list(map(len,P))==[60,57]
assert all(p==a|b for p,a,b in zip(P,T,S,strict=True))
for a,b in zip(T,S,strict=True):
    assert {u for f in a for u in f}&{u for f in b for u in f}=={2}
B=set(D['K']);A=set(D['names']);Y=set(D['copies'])
assert B==set(range(14,22)) and A=={15,16} and Y=={22,23}
assert S[0]|S[1]==K(B)|{e(2,u)for u in B-{14}}|{e(q,u)for q in Y for u in B-A}|{e(11,q)for q in Y}|K(Y)|{(11,14),(12,14)}
assert D['trigger']==[11,13] and D['rail']==[2,15] and D['bankrail']==[22,23]
for h,r in enumerate(D['ghost']):
    assert len(r)==24;rotation(r,P[h]|{(2,15),(22,23)})
# If the trigger agrees, 11 uses the colour of 2. Its edge to 14
# excludes the remaining shell name at 2. Each copy sees 11 and the
# six other shell names, and the copies are adjacent.
seen=set()
for w in D['words']:
    assert len(w)==24 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in G)
    assert w[11]==w[13]==w[2] and w[2] not in {w[u]for u in B}
    row=tuple(tuple(sorted(A)).index(next(a for a in A if w[q]==w[a]))for q in sorted(Y))
    seen.add(row)
assert seen=={(0,1),(1,0)}
print('24/117 exact nine, actual two-name bank, both orientations, simultaneous open output rails')
