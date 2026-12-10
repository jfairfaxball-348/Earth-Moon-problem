"""Independent exact replay of distributed-palette Hall constraints."""
import json
from itertools import combinations
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver

root=Path(__file__).resolve().parent

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def read(name):return json.loads((root/name).read_text())
def native(D):
    n=D['n'];P=[{edge(*f)for f in q}for q in D['pages']]
    assert not P[0]&P[1] and all(len(p)==len(q) for p,q in zip(P,D['pages']))
    for P0,C in zip(P,D['rot']):
        assert len(C)==n
        T=nx.PlanarEmbedding()
        T.set_data(dict(enumerate(C)));T.add_nodes_from(range(n));T.check_structure()
        assert {edge(a,b)for a,b in T.edges}==P0
        assert nx.check_planarity(nx.Graph(sorted(P0)))[0]
    return P[0]|P[1]
def comparison_constraint(F):
    # The 15 partitions of 4 actual labels, normalized by first occurrence.
    E=[]
    def go(A):
        if len(A)==4:
            E.append(A)
            return
        for c in range(max(A,default=-1)+2):go(A+(c,))
    go(())
    assert len(E)==15
    out={}
    for W in E:
        n=12
        v=lambda i,c:1+9*i+c
        C=[[v(i,c)for c in range(9)]for i in range(n)]
        C.extend([-v(i,c),-v(i,d)]for i in range(n)for c,d in combinations(range(9),2))
        C.extend([-v(a,c),-v(b,c)]for a,b in F for c in range(9))
        C+= [[v(i,c)]for i,c in enumerate(W)]
        with Solver(name='cadical195',bootstrap_with=C)as s:
            out[W]=s.solve()
    return out
def verify_gates():
    for D in read('native-gates.json')+[read('literal-comparator.json')]:
        assert D['n']==12
        E=native(D);W=D['word8'];k=D['first_group']
        K={edge(a,b) for a,b in combinations(range(4,12),2)}
        L={(0,1),(2,3)} if D.get('literal') else set()
        assert E==K|L|{(a,i)for a in (0,1)for i in range(4,4+k)}|{(a,i)for a in (2,3)for i in range(4+k,12)}
        assert min(W)==0 and max(W)==7 and all(W[a]!=W[b]for a,b in E)
        truth=comparison_constraint(E)
        polar={(0,1,0,1),(0,1,1,0)}
        admitted={w for w,b in truth.items() if b}
        assert admitted=={w for w in truth if w not in polar and all(w[a]!=w[b]for a,b in L)}
        print('native 12-site Hall gate',len(E),'edges, split',k,8-k,'exact eight;',len(admitted),'interface patterns in nine')
def verify_target(d):
    n=d['n'];m=d['old_n'];E={edge(*e)for e in d['edges']}
    sect=native(d['old']);assert sect=={f for f in E if f[1]<m}
    W=d['word10'];assert len(W)==n and max(W)==9 and all(W[a]!=W[b]for a,b in E)
    v=lambda i,c:1+9*i+c
    C=[[v(i,c)for c in range(9)]for i in range(m)]
    C.extend([-v(i,c),-v(i,d)]for i in range(m)for c,d in combinations(range(9),2))
    C.extend([-v(a,c),-v(b,c)]for a,b in sect for c in range(9))
    top=9*m;eqs={}
    def eq(a,b):
        nonlocal top
        f=edge(a,b)
        if f in eqs:return eqs[f]
        top+=1;s=eqs[f]=top
        for c in range(9):
            C.extend(([-s,-v(a,c),v(b,c)],[s,-v(a,c),-v(b,c)]))
        return s
    checked=set(range(m));rebuild=set(sect)
    for gate in d['blocks']:
        k=gate['k'];P=gate['private'];ports=gate['port_sets']
        assert len(P)==len(ports)==k and not checked & set(P)
        checked.update(P)
        rebuild|={edge(*f)for f in combinations(P,2)}
        rebuild|={edge(u,w)for u,R in zip(P,ports)for w in R}
        assert all(len(set(s))==10-k and all(0<=t<m for t in s)for s in ports)
        groups=sorted({tuple(s)for s in ports})
        if k==8:
            (a,b),(c,d0)=groups;assert len({a,b,c,d0})==4
            C.extend(([-eq(a,c),-eq(b,d0),eq(a,b)],[-eq(a,d0),-eq(b,c),eq(a,b)]))
        else:
            assert len(groups)==1
            C.append([eq(a,b)for a,b in combinations(groups[0],2)])
    assert checked==set(range(n)) and rebuild==E
    assert max(map(len,nx.find_cliques(nx.Graph(E))))<9
    with Solver(name='cadical195',bootstrap_with=C)as s:assert not s.solve()
    print(n,len(E),'exact ten by independent local Hall constraints')
    if len(E)==6*n-12:
        assert len({a for b in d['blocks'][0]['port_sets']for a in b})==4
        print('Nonbiplanar: a four-vertex separator cannot separate two packed triangulations.')

def main():
    verify_gates()
    for i in (3,30,35,36):verify_target(read(f'target-{i}.json'))
if __name__=='__main__':main()
