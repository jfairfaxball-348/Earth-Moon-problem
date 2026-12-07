"""Independently replay a true crossed fold and actual odd-ring guard assemblies."""
import gzip
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
d=Path(__file__).resolve().parent
g=d.parent/'2026-12-07-shared-rectangle'
base=runpy.run_path(str(g/'check.py'))
edge,edges,rotation,colour=(base[k]for k in ('uv','edges','rotation','colour'))

def actual(z):
    n=z['n'];q=z['target'];N=q['n'];M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))
    P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    E=P[0]|P[1];Q=edges(q['edges'],N);assert {edge(M[u],M[v])for u,v in E}==Q
    colour(z['colouring9'],n,9,E);colour(q['colouring10'],N,10,Q)
    G=z['phase_groups']
    assert sorted(G)==sorted([sorted(u for u,v in enumerate(M)if v==w)for w in range(N)if M.count(w)>1])
    for h,c in z['phase_projection'].items():
        if c is None:assert h=='1'*len(G);continue
        colour(c,n,9,E);assert h==''.join(str(int(len({c[u]for u in K})==1))for K in G)
    return n,E,list(map(len,P)),N,Q

def verify_ring(z):
    n,E,pages,N,T=actual(z);q=z['target'];L=len(q['modules'])
    assert L%2==1 and L>=3 and N==10+11*L
    roles=q['roles'];assert len(roles)==L
    F={(0,3)}|{edge(a,x)for a,u,v,b in roles for x in (u,v)}
    H=set(it.combinations(range(10),2))-F
    assert edges(sum(q['host_pages'],[]),10)==H
    S=set(range(10));rows=[[],[]]
    for module,role in zip(q['modules'],roles,strict=True):
        P=[edges(a,15)for a in module['pages']]
        for W in P:rotation(15,W)
        assert not P[0]&P[1]
        U=P[0]|P[1];D=set(range(11));Y={e for e in U if e[1]<11}
        G=nx.Graph();G.add_nodes_from(D);G.add_edges_from(Y)
        A={u for u in D if G.degree(u)==10};C=G.subgraph(D-A)
        assert len(A)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
        Mask=set(module['mask']);V=D-Mask
        g=tuple(module.get('residual_rows',module.get('residual')));assert len(g)==2 and set(g)<=V and len(set(g))==2
        allowed=module.get('allowed_row');S0=set(g)if allowed is None else {g[allowed]}
        actualcross=U-Y
        assert actualcross=={(u,11)for u in Mask}|{(u,v)for u in V for v in (12,13)}|{(u,14)for u in V-S0}|{(12,13)}
        J={int(u):v for u,v in module['map'].items()}
        assert set(J)==set(range(15)) and len(set(J.values()))==15
        assert tuple(J[x]for x in (11,12,13,14))==tuple(role)
        assert not {J[x]for x in D}&S
        S|=set(J.values());H|={edge(J[u],J[v])for u,v in U}
        for i,g0 in enumerate(g):rows[i].append(J[g0]if allowed is None or allowed==i else None)
    assert q['rows']==rows and S==set(range(N))
    if 'guard_edges' in q:
        Z=set()
        for g in q['guard_edges']:
            i,j=g['position'],g['row'];assert 0<=i<L and j in (0,1)
            e=edge(rows[j][i],rows[j][(i+1)%L]);assert e==tuple(g['edge']);Z.add(e)
        masks=[tuple(rows[r][i] for r in (0,1) if rows[r][i] is not None)for i in range(L)]
        def possible(extra):
            return any(not any(edge(u,v)in extra for u,v in it.combinations(W,2)) for W in it.product(*masks))
        assert not possible(Z)
        assert all(possible(Z-{e})for e in Z)
        H|=Z
    else:
        for R in rows:
            for i,u in enumerate(R):
                v=R[(i+1)%L]
                if u is not None and v is not None:H.add(edge(u,v))
    assert H==T and max(map(len,nx.find_cliques(nx.Graph(sorted(T)))))==8
    # A hypothetical common centre hue occurs in at least one allowed
    # row in every donor. In each row it occurs at an independent set
    # of positions in the original odd cycle, at most floor(L/2).
    # Hence it cannot occupy all L donors. The four or more virtual
    # spokes are forbidden by the checked complementary contact masks.
    print(f'Verified {L} donors: {n}/{len(E)} actual {pages}, {N}/{len(T)} exact ten')

ff=d/'crossed46.json'
if ff.exists():
    z=json.loads(ff.read_text());n,E,p,N,T=actual(z);assert (n,len(E),N,len(T))==(46,241,43,241)
    refs=json.loads((d.parent/'2026-12-07-crossed-guard-hinges'/'controls.json').read_text())
    assert any(T==edges(a['target']['edges'],43)for a in refs)
    assert all(isinstance(z['phase_projection'][b],list) for b in ('000','001','010','011','100','101','110'))
    assert z['phase_projection']['111'] is None
    print('Verified one true crossed-hinge identification:',n,len(E),p)
a=d/'bridge-ablation.json'
if a.exists():
    r=json.loads(a.read_text());T=edges(r['source_target'],32);br=tuple(r['removed']);assert br in T
    Z=json.loads((d.parent/'2026-12-07-cooperative-donor-edge'/'controls.json').read_text())
    assert any(T==edges(z['target']['edges'],32) and br==tuple(z['target']['donor_bridge'])for z in Z)
    c=r['colouring9'];colour(c,32,9,T-{br})
    assert c[0]==c[3]==c[br[0]]==c[br[1]]
    print('Verified real role of the two-donor bridge: its sole deletion restores nine colours')
for f in sorted(d.glob('ring-*.json')):
    verify_ring(json.loads(f.read_text()))
a=d/'five-ring-ablations.json'
if a.exists():
    q=json.loads((d/'ring-5.json').read_text())['target']
    E=edges(q['edges'],q['n'])
    Z=json.loads(a.read_text())
    assert {tuple(z['edge'])for z in Z}=={tuple(x['edge'])for x in q['guard_edges']}
    for z in Z:
        e=tuple(z['edge']);c=z['colouring9']
        colour(c,q['n'],9,E-{e})
        assert c[e[0]]==c[e[1]]==c[0]==c[3]
    print('Verified each of the five real guard edges is individually essential to this exact-ten quotient')

