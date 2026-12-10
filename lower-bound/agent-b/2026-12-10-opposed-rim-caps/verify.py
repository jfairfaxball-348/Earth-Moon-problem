"""Replay native charts and exact ordinary colouring of the actual rim caps."""
from itertools import product, combinations
from pathlib import Path
import json
import networkx as nx
p=Path(__file__).resolve().parent

def e(a,b):
    assert a!=b
    return tuple(sorted((a,b)))
def load(name):return json.loads((p/name).read_text())
def edge_sets(D):
    P=[{e(*f) for f in q} for q in D['pages']]
    assert not P[0]&P[1]
    assert all(len(S)==len(q) for S,q in zip(P,D['pages']))
    E=P[0]|P[1]
    for q,R in zip(P,D['rot']):
        assert len(R)==D['n']
        T=nx.PlanarEmbedding()
        T.set_data(dict(enumerate(R)));T.add_nodes_from(range(D['n']));T.check_structure()
        assert {e(a,b) for a,b in T.edges}==q
        G=nx.Graph(sorted(q));assert nx.check_planarity(G)[0]
    assert all(D['word'][a]!=D['word'][b] for a,b in E)
    return E
def scan(D,E,k):
    K,R,U=D['clique'],D['rim'],D['receivers']
    assert K==list(range(5)) and R==list(range(5,10)) and U==list(range(10,D['n']))
    assert all(e(a,b) in E for a,b in combinations(K,2))
    assert all(e(a,b) in E for a,b in combinations(U,2))
    known={i:i for i in K}
    M={}
    for w in product(range(k), repeat=5):
        V=known|dict(zip(R,w))
        if any(a in V and b in V and V[a]==V[b] for a,b in E):
            continue
        lists=[{c for c in range(k)}-{V[t] for t in V if e(t,u) in E} for u in U]
        for z in product(*lists):
            if len(set(z))!=len(U):continue
            Q=V|dict(zip(U,z));W=[Q[i] for i in range(D['n'])]
            M.setdefault(len(set(w)),[]).append(W)
    return M
def main():
    for f,n,m,expected in [('switch-1257.json',12,57,{3,4}),('triangle-1366.json',13,66,{4,5}),('triangle-1357.json',13,57,{4,5})]:
        D=load(f);E=edge_sets(D)
        assert D['n']==n and len(E)==m
        assert not scan(D,E,8)
        M=scan(D,E,9)
        assert set(M)==expected
        if n==12:
            flags=D['flags']
            model={sum((w[a]==w[b])<<i for i,(a,b) in enumerate(flags)) for L in M.values() for w in L}
            assert len(model)==11 and model=={int(x) for x in D['words']}
            for w in M[3]:
                rim=[w[a] for a in D['rim']]
                spare=set(range(5,9))-set(rim)
                singleton={c for c in rim if rim.count(c)==1}
                assert len(spare)==len(singleton)==1
                assert {w[a] for a in D['receivers']}==spare|singleton
        print(n,m,'two verified sheets, exact nine, rim sizes',sorted(M))
    D=load('target-19102.json')
    A=edge_sets(D['proper9_sparse'])
    B={e(*f) for q in D['rank_upper_cap']['pages'] for f in q}
    R=D['rim'];K=range(13,19)
    cycle={e(a,R[(i+1)%5]) for i,a in enumerate(R)}
    assert B==cycle|set(combinations(K,2))|{e(a,b) for a in R for b in K}
    assert A&B==cycle
    E={e(*f) for f in D['edges']};assert E==A|B and len(E)==102
    W=D['word10'];assert len(W)==19 and max(W)==9 and all(W[a]!=W[b] for a,b in E)
    assert max(map(len,nx.find_cliques(nx.Graph(E))))==8
    print('19/102 exact ten: the shared literal rim must use at least four and at most three in any nine-word.')
    assert len(E)==6*19-12
    assert {f for f in E if set(f)<=set(R)}==cycle
    assert not any(a in range(13,19) and b in set(range(13))-set(R) or
                   b in range(13,19) and a in set(range(13))-set(R) for a,b in E)
    print('The full target is nonbiplanar by the triangulated pentagon-separator lemma.')

if __name__=='__main__':main()
