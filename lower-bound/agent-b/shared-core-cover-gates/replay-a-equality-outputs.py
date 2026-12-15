"""Independent Agent A #1444 audit at 0af410c6. Requires NetworkX and PySAT."""
import json,sys
from itertools import product
import networkx as nx
from pysat.solvers import Cadical195
from pathlib import Path
from collections import Counter

def rgs(n,k=0):
    if not n:yield ()
    else:
        for i in range(k+1):
            for w in rgs(n-1,max(i+1,k)):
                yield (i,)+w
def run(k,E,n):
    v=lambda i,c:1+i*k+c
    S=Cadical195()
    for i in range(n):
        S.add_clause([v(i,c) for c in range(k)])
        for c in range(k):
            for d in range(c):S.add_clause([-v(i,c),-v(i,d)])
    for i,j in E:
        for c in range(k):S.add_clause([-v(i,c),-v(j,c)])
    return S,v
if len(sys.argv)!=3: raise SystemExit('Usage: python replay-a-equality-outputs.py binary-switch.json ternary-switch.json')
for f in map(Path,sys.argv[1:]):
    z=json.loads(f.read_text());n=z['n'];E={tuple(e) for e in z['edges']};P=[{tuple(e) for e in q} for q in z['pages']]
    assert len(E)==len(z['edges']) and P[0]|P[1]==E and not P[0]&P[1]
    assert all(z['word9'][i]!=z['word9'][j] for i,j in E)
    circles=[]
    for es,R in zip(P,z['rot']):
        g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(es)
        assert nx.check_planarity(g)[0]
        emb=nx.PlanarEmbedding();emb.set_data({i:r for i,r in enumerate(R)});emb.check_structure()
        assert {tuple(sorted(e)) for e in emb.edges()}==es
        seen=set();circles.append([emb.traverse_face(i,j,seen) for i,j in emb.edges() if (i,j) not in seen])
    X=z['output_pairs'];T=[]
    for i,j in X:
        T.append([k for k,F in enumerate(circles) if any(i in b and j in b and max(b)>=15 for b in F)])
    assert T==([[1],[0]] if len(X)==2 else [[1],[1],[0]])
    S,v=run(9,E,n)
    bv=[[1+n*9+i] for i in range(len(X))]
    for t,(i,j) in enumerate(X):
        b=bv[t][0]
        for c in range(9):
            S.add_clause([-b,-v(i,c),v(j,c)])
            S.add_clause([b,-v(i,c),-v(j,c)])
    count=Counter()
    for W in rgs(7):
        if any(i>=15 and j>=15 and W[i-15]==W[j-15] for i,j in E):continue
        sets=[{W[j-15] for j in range(15,n) if (i,j) in E} for i in range(15)]
        h=len(set.intersection(*sets));a=[v(15+i,c) for i,c in enumerate(W)]
        lift=S.solve(assumptions=a)
        count[h,lift]+=1
        if h==2:
            for B in product((False,True),repeat=len(X)):
                assert S.solve(assumptions=a+[b[0]*(1 if t else -1) for b,t in zip(bv,B)])==(sum(B)==1),(f,W,B)
    S8,_=run(8,E,n)
    assert count[2,True]==30 and count[3,False]==1 and sum(count.values())==409
    assert S8.solve()
    w8=[c for i in range(n) for c in range(8) if 1+i*8+c in S8.get_model()]
    assert len(w8)==n and all(w8[i]!=w8[j] for i,j in E)
    print(f.name,n,len(E),list(map(len,P)),T,dict(count),'literal word8:',w8,flush=True)
