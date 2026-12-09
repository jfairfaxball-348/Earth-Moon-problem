from pathlib import Path
import collections
import json
import itertools as I

D=Path(__file__).resolve().parent
def edge(a,b):
    return tuple(sorted((a,b)))
def potential(n,P):
    E=set.union(*P)
    N=[{u:{v for v in range(n)if edge(u,v)in p}for u in range(n)}for p in P]
    U={u:N[0][u]|N[1][u]for u in range(n)}
    counted=collections.Counter(); wins=[]
    for x,y in sorted(E):
        if len(U[x])!=11 or len(U[y])!=11:continue
        counted[len(U[x]-U[y]-{y})]+=1
        for a,b in [(x,y),(y,x)]:
            X,Y=U[a]-{b},U[b]-{a}
            for u in X-Y:
                for i in range(2):
                    if edge(u,a)not in P[i]:continue
                    Pairs=N[i][a]|(N[i][b]if edge(a,b)in P[i]else set())
                    # A star can also reach recipients already present as real edges.
                    if all(v in Pairs or edge(u,v)in E for v in Y-X):
                        wins.append((x,y,a,b,u,i))
    return counted,wins
c=json.loads((D/'star-control.json').read_text())
P=[set(map(tuple,c['edges_page0'])),set(map(tuple,c['edges_page1']))]
assert not P[1]
# K2,9 on two poles and nine ordinary sites is planar. The pole edge
# is a chord of a quadrilateral, and the last two sites are leaves.
assert P[0]==set(I.product((0,1),range(2,11)))|{(0,1),(0,11),(1,12)}
assert all(c['proper_three'][a]!=c['proper_three'][b]for a,b in P[0])
assert {(0,1),(0,2),(1,2)}<=P[0]
assert {(0,11),(0,1),(1,12)}<=P[0] and (11,12)not in set.union(*P)
assert (0,1,0,1,11,0)in potential(c['n'],P)[1]
# Use the established literal control; its seven-colouring and rotations
# are independently replayed by the earlier low-contraction checker.
x=json.loads((D.parents[2]/'validation'/'degree11_witness.json').read_text())
Q=[set(map(tuple,x[f'edges_part{i}']))for i in (1,2)]
counts,wins=potential(x['num_vertices'],Q)
assert counts=={4:1,5:6,6:12,7:30,8:18} and not wins
print('21-edge positive star control; 67 fixed-page low-edge controls with no star certificate.')

# A larger inherited low core does distinguish the two reducers.
R={11,31,32}; a=14
F=set.union(*Q)
N={u:{v for v in range(42)if edge(u,v)in F}for u in range(42)}
assert all(len(N[u])==11 for u in R) and all(edge(u,v)in F for u,v in I.combinations(R,2))
X=N[11]-R; Y=N[32]-R
assert a in Y-X and X-Y=={10,13,16,26,27,38,39}
def reachable(v,page):
    S={v}
    while True:
        t=S|{u for u in R if any(edge(u,b)in page for b in S)}
        if t==S:break
        S=t
    return {b for b in range(42)if b not in R and any(edge(b,u)in page for u in S)}
assert X-Y <= N[a]|reachable(a,Q[0])|reachable(a,Q[1])
for u in range(42):
    if u in R:continue
    for v in (reachable(u,Q[0])&reachable(u,Q[1]))-N[u]-{u}:
        assert not (N[v]&N[u]&R)
print('Inherited triangle {11,31,32}: one-source star succeeds; no common-low two-page identification.')
