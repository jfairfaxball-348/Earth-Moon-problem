"""Check printed original quiet components, genuine probes, and exact gate incidences."""
import base64,gzip,json,itertools as it
from pathlib import Path
import networkx as nx


def e(u,v):return tuple(sorted((u,v)))


def es(U):return {e(*f)for f in U}


def K(U):return es(it.combinations(U,2))


def G(V,E):
    x=nx.Graph()
    x.add_nodes_from(V)
    x.add_edges_from(E)
    return x


def verify(d,z):
    E=es(z['edges'])
    P=list(map(es,z['pages'])) if 'pages'in z else [es(z[f'edges_part{k}'])for k in (1,2)]
    n=z['n']
    assert not P[0]&P[1] and P[0]|P[1]==E
    for W in P:
        ok,R=nx.check_planarity(G(range(n),W))
        assert ok
        R.check_structure()
    p=z.get('original_apex',z.get('apex'))
    q=z.get('second_probe',z.get('probe'))
    X=set(range(q))-{p}
    base=es(d['edges'])
    F=es(z.get('frame',z['edges']))
    assert base==F&K(set(range(q)))
    assert e(p,q) in F
    f=[W&F for W in P]
    I=[i for i,W in enumerate(f)if all(q not in h for h in W)]
    assert I
    k=I[0]
    components=set(map(frozenset,nx.connected_components(G(X,f[k]&K(X)))))
    direct={u for u in X if e(u,q)in F}
    if 'actual_cut_partition'in z:
        assert components==set(map(frozenset,z['actual_cut_partition']))
        assert direct==set(z['chosen_right_sources'])
    if 'direct_right'in z:assert direct==set(z['direct_right'])
    if 'actual_gates'in z:
        assert direct==set(z['native_direct'])
        core=set(range(q+1))
        E2=F.copy()
        seats=[]
        for g in z['actual_gates']:
            A=set(g['D'])
            H=set(g['H'])
            r=g['actual_right']
            assert r not in direct and A&core=={p} and len(A)==11 and H<A-{p}
            core|=A
            Q=E&K(A)
            cl={v for v in A if sum(v in f for f in Q)==len(A)-1}
            cycle=A-cl
            ring=G(cycle,Q&K(cycle))
            assert len(cl)==6 and len(cycle)==5 and nx.is_connected(ring)
            assert all(t==2 for _,t in ring.degree())
            assert Q==K(cl)|es(ring.edges)|es(it.product(cl,cycle))
            E2|=Q|es(it.product([q],A-H))|es(it.product([r],H))
            seats.append(r)
        assert E2==E and core==set(range(n))
        assert all(len(C&set(seats))<=1 for C in components)
        w=z['colouring9']
        assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
        print('native real seats',seats)
    else:
        assert E==F
    print(f'{n}/{len(E)} on both original sheets {[len(W)for W in P]}; {len(direct)} direct right contacts; quiet components {[len(C)for C in sorted(components,key=len,reverse=True)]}')


if __name__=='__main__':
    f=Path(__file__).with_name('receipt.json.gz.b64')
    z=json.loads(gzip.decompress(base64.b64decode(f.read_text())))
    for k,a in sorted(z['cases'].items()):
        verify(z['base'],a)
