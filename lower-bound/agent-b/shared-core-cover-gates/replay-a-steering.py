import json,sys
from itertools import product
import networkx as nx
from pysat.solvers import Cadical195
from pathlib import Path
from collections import Counter
HERE=Path('.')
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
for number in (0,2):
    f=Path(sys.argv[1 if number==0 else 3])
    z=json.loads(f.read_text()); base=json.loads(Path(sys.argv[2]).read_text()); n=z['n']
    E={tuple(e) for e in z['edges']}; P=[{tuple(e) for e in q} for q in z['pages']]
    assert P[0]|P[1]==E and not P[0]&P[1] and len(E)==120
    V=range(n)
    for p,R in zip(P,z['rot']):
        g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(p)
        assert nx.check_planarity(g)[0]
        emb=nx.PlanarEmbedding();emb.set_data({i:r for i,r in enumerate(R)});emb.check_structure()
        assert {tuple(sorted(e)) for e in emb.edges()}==p
    M={0:0,7:11,11:7,1:8,8:1,2:9,9:2,3:10,10:3,4:12,12:4,5:13,13:5,6:14,14:6} if number==0 else {}
    move=lambda e: tuple(sorted(M.get(i,i) for i in e))
    tap=tuple(z['readout']);deleted={tuple(e) for e in z['removed']}
    assert all(((set(map(move,old))-deleted)|({tap} if i==z['readout_page'] else set()))==P[i] for i,old in enumerate(base['pages']))
    assert all(z['word9'][u]!=z['word9'][v] for u,v in E)
    pre=E-{tap}; X=z['removed']; S,v=run(9,pre,n); g=1+n*9
    for c in range(9):S.add_clause([-g,-v(tap[0],c),-v(tap[1],c)])
    for t,(i,j) in enumerate(X,1):
        b=g+t
        for c in range(9):
            S.add_clause([-b,-v(i,c),v(j,c)])
            S.add_clause([b,-v(i,c),-v(j,c)])
    G=sorted((i,j) for i,j in pre if i>=15)
    T=[[j-15 for j in range(15,n) if (i,j) in pre] for i in range(15)]
    counts=Counter(); found={}; all_states={}
    for W in rgs(10):
        if max(W)>=9 or any(W[i-15]==W[j-15] for i,j in G):continue
        if len(set.intersection(*({W[j] for j in t} for t in T)))!=2:continue
        word=''.join(map(str,W)); a=[v(15+i,c) for i,c in enumerate(W)]
        states=tuple(tuple(tag for c,d,tag in ((1,-1,'10'),(-1,1,'01')) if S.solve(assumptions=a+[sg*g,c*(g+1),d*(g+2)])) for sg in (-1,1))
        counts.update([states]);all_states[word]=states
        if len(states[0])==2 and len(states[1])==1: found.setdefault(states[1][0],[]).append(word)
    assert found==z['steered'] and sum(counts.values())==1848
    for word in z['named_cases']:
        assert len(all_states[word][1])==1
        idx=['10','01'].index(all_states[word][1][0]); u=X[idx][0]
        a=[v(15+i,int(c)) for i,c in enumerate(word)]
        hue={c for c in range(9) if S.solve(assumptions=a+[g,v(u,c)])}
        assert hue==set(range(9))-set(map(int,word))
        for w in z['examples'][word]:
            assert len(w)==n and ''.join(map(str,w[15:]))==word and all(w[i]!=w[j] for i,j in pre)
            sig=''.join(str(int(w[i]==w[j])) for i,j in X)
            assert sig in all_states[word][0]
        print(f.name,word,all_states[word],sorted(hue),flush=True)
    print(f.name, list(map(len,P)),sorted(counts.items()),flush=True)
