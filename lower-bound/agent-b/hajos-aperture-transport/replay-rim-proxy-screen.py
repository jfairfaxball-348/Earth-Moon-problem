"""Replay the local pentagon profile screen using proper nine-colourings only."""
import json,sys
from functools import reduce
from operator import or_
from itertools import combinations,combinations_with_replacement,product
import networkx as nx
d=json.load(open(sys.argv[1]))
n=d['n']; rim=[0,2,15,20,5]; k=list(range(37,42))
E=set(map(tuple,d['edges']))
P=[set(map(tuple,p)) for p in d['pages']]
def faces(rot):
    W={(i,j)for i,N in enumerate(rot)for j in N};F=set()
    while W:
        u,v=start=min(W); s=set()
        while (u,v)in W:
            W.remove((u,v));s.add(u)
            u,v=v,rot[v][rot[v].index(u)-1]
        assert (u,v)==start
        F.add(frozenset(s))
    return F
saved=[faces(r)for r in d['rot']]
def sample(P):
    out=[]
    for p in P:
        g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(p)
        ok,e=nx.check_planarity(g)
        if not ok:return
        out.append(faces([list(e.neighbors_cw_order(i))for i in range(n)]))
    return out
def collect(f):
    return {a|b for a,b in product(*f) if len(a|b)>=8}, {e for fs in f for a in fs for e in combinations(sorted(a),2) if e not in E}
Rs,Es=collect(saved); R,Ee=set(Rs),set(Es); charts=1
for i in (0,1):
    for e in sorted(P[i]):
        Q=[set(p) for p in P];Q[i].remove(e);Q[1-i].add(e)
        f=sample(Q)
        if f:
            charts+=1;a,b=collect(f);R|=a;Ee|=b
R |= {frozenset(q) for row in R for q in combinations(sorted(row),8)}
def tasks(mode):
    cut={'01231':{(2,5)},'01232':{(5,15)}}.get(mode,set())
    assert all(rim.index(u)>=0 and mode[rim.index(u)]==mode[rim.index(v)] for u,v in cut)
    active=sorted(Ee-cut)
    small=sorted(map(sorted,(r for r in R if len(r)==8)))
    big=sorted(map(sorted,(r for r in R if len(r)>=9)))
    return [(r,e)for r in big for e in [None]+active]+[(r,None)for r in small],list(combinations(active,2))
def validate(mode,W):
    assert W
    for w in W:
        assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
        assert [w[v]for v in rim]==list(map(int,mode)) and [w[v]for v in k]==list(range(4,9))
    assert all(len({w[v]for w in W})>1 for v in range(37) if v not in rim)
    T,U=tasks(mode)
    assert all(any(len({w[i]for i in r})<min(len(r),9) and (e is None or w[e[0]]!=w[e[1]])for w in W)for r,e in T)
    assert all(any(w[a]!=w[b] and w[c]!=w[d] for w in W) for (a,b),(c,d) in U)
modes={mode for mode in d['rim_profiles'] if max(map(int,mode))==3}

W=json.load(open(sys.argv[2]))
assert set(W)==modes and sum(map(len,W.values()))==19
assert (charts,len(Rs),len(R),len(Es),len(Ee))==(11,110,385,14,19)
rows=sorted(map(sorted,R))
for mode in sorted(modes):
    Z=W[mode]; validate(mode,Z)
    # A mask is the available list at a new cap touching this entire row.
    L=[[511^reduce(or_,(1<<w[v]for v in row),0) for row in rows] for w in Z]
    def pair_lifts(i,j):
        return any(a and b and (a|b).bit_count()>=2 for a,b in ((l[i],l[j])for l in L))
    assert all(pair_lifts(i,j) for i,j in combinations_with_replacement(range(len(rows)),2))
    print(mode,len(Z))
print('385 rows, 74,305 unordered cap pairs (repetitions allowed), 19 local chords, five exact-four rim profiles.')
