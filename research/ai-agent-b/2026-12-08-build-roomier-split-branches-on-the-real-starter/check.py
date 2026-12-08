"""Check labelled native starters, Ore rank, actual shared branch labels and hereditary Euler budgets."""
from itertools import combinations, product
from pathlib import Path
import json
import networkx as nx

ROOT = Path(__file__).parent
NEG = -10**8


def edge(*ab):
    return tuple(sorted(ab))


def edges(src):
    return {edge(*f) for f in src}


def K(U):
    return set(combinations(sorted(U), 2))


def pentjoin(A, B):
    assert len(B) == 5
    return K(A) | {edge(a,b) for a,b in product(A,B)} | {edge(a,b) for a,b in zip(B,B[1:]+B[:1])}


def check_starter(s):
    U, p, q = s['tips'], s['p'], s['q']
    assert p in range(7) and p not in U and q not in {*U,p}
    E = pentjoin(list(range(7)),list(range(7,12))) - K(U)
    assert E == edges(s['edges'])
    assert edges(s['unremoved']) == E | K(U)
    assert all(edge(p,v) in E for v in range(12) if v != p)
    assert all(edge(q,v) in E for v in U)
    return E


def check_body(b):
    n = b['n']
    E, V = K(range(8)), set(range(8))
    Bs = [V.copy()]
    if 'steps' in b:
        rows = [(s['remove'],s['body'],s['l'],s['r'],'K8') for s in b['steps']]
    else:
        rows = [(s['cut'],s['inner'],s['attach_left'],s['attach_right'],s['receiver']) for s in b['ore_steps']]
    for (u,v),X,L,R,kind in rows:
        assert edge(u,v) in E and set(L)|set(R)==set(X) and not set(L)&set(R)
        assert not V & set(X) and u!=v and L and R
        if kind=='K8':
            assert len(X)==len(set(X))==7
            T=K(X)
        else:
            assert kind=='K5+C5' and len(X)==len(set(X))==9
            T=pentjoin(X[:4],X[4:])
            assert set(X[:4])<=set(L)|set(R)
        E.remove(edge(u,v))
        E |= T | {edge(u,w) for w in L} | {edge(v,w) for w in R}
        V |= set(X)
        Bs.append(set(X)|{u,v})
    assert E==edges(b['edges']) and V==set(range(n))
    w=b['eight'];assert len(w)==n and 0<=min(w)<=max(w)<8 and all(w[u]!=w[v]for u,v in E)
    if 'root' in b:
        G=nx.Graph(sorted(E))
        C7=sorted([sorted(k)for k in nx.find_cliques(G)if len(k)>=7])
        assert C7==b['all_cliques_at_least7'] and all(b['root'] in k and len(k)==7 for k in C7)
    return E, Bs


def opt_table(vs, sep, E, kids):
    vs=sorted(vs); sep=sorted(sep)
    assert set(sep)<=set(vs)
    new=sorted(set(vs)-set(sep)); N=len(new);idx={v:i for i,v in enumerate(vs)}
    B=[sum(1<<idx[w] for w in vs if edge(v,w) in E) for v in vs]
    pay=sum(1<<idx[v] for v in new); out={}
    kidsep=[list(map(idx.get,L)) for L,Q in kids]
    for M in range(1<<len(vs)):
        d=sum((B[i]&M).bit_count()for i in range(len(vs)) if (M>>i)&1)//2
        n=(M&pay).bit_count()
        score=[NEG]*4;score[min(3,n)]=d-6*n
        for (L,Q),W in zip(kids,kidsep,strict=True):
            key=sum(1<<i for i,j in enumerate(W)if (M>>j)&1)
            dp=Q[key];rr=[NEG]*4
            for u,p in enumerate(score):
                for v,q in enumerate(dp):
                    s=min(3,u+v);rr[s]=max(rr[s],p+q)
            score=rr
        key=sum(1<<i for i,v in enumerate(sep) if (M>>idx[v])&1)
        best=out.setdefault(key,[NEG]*4)
        for n in range(4):best[n]=max(best[n],score[n])
    return out


def inherited(z, Bs):
    """Every edge and vertex is charged in its topmost literal bag."""
    S=z['starter'];p,q=S['p'],S['q'];F=edges(S['edges']);C=[]
    for row in z['branches']:
        x,y=row['tips'];M=row['map'];base={p,q,x,y};U=edges(row['outside'])
        bags=[base|{M[v]for v in B}for B in Bs]
        current=set(range(12));parts=[]
        for V in bags:
            L=V & current
            assert L==base if not parts else L==(V & parts[-1][0])
            A=U & K(V);U-=A;parts.append((V,L,A))
            current|=V
        assert not U
        memo=[]
        for V,L,A in reversed(parts):
            B=opt_table(V,L,A,memo);memo=[(sorted(L),B)]
        C+=memo
    return opt_table(range(12),[],F,C)[0][3]


def check_target(z):
    n=z['n']; S=z['starter'];F=check_starter(S);p,q=S['p'],S['q'];B,Bs=check_body(z['body'])
    E=set(F);U=set(range(12));d=z['body']['n'];s=z['shared_body_vertex'];A=z['tip_assignment']
    assert len(A)==d and set(A)<={0,1}
    assert {tuple(g['tips']) for g in z['branches']}==K(S['tips'])
    assert len(z['branches'])==len(K(S['tips']))
    for g in z['branches']:
        x,y=g['tips'];M=g['map'];assert len(M)==len(set(M))==d and M[s]==q and set(M)&U=={q}
        R={edge(M[u],M[v])for u,v in B}|{edge(p,v)for v in M}|{edge((x,y)[h],v)for h,v in zip(A,M,strict=True)}
        assert edges(g['outside'])==R-F
        assert R & F == {edge(p,q),edge(q,(x,y)[A[s]])}
        U |= set(M); E |= R
    assert E==edges(z['edges']) and U==set(range(n))
    w=z['colouring10'];assert len(w)==n and 0<=min(w)<=max(w)<10 and all(w[u]!=w[v]for u,v in E)
    # If there were nine colours, p removes its hue from all other vertices.
    # The old clique and pentagon outside the independent tip set force a
    # repeated tip colour. The corresponding branch would lose that hue as
    # well, contrary to the rank-eight Ore construction just replayed above.
    sc=inherited(z,Bs)
    assert sc==z['density']['score'] and sc<=-12
    return n,len(E),sc


def check_native_cap(z):
    V=z['vertices'];p=z['pole'];x,y=z['outer_ports'];u,v=z['real_cut_tips']
    W=list(map(edges,z['pages']));E=set.union(*W)
    assert len(V)==11 and len(E)==45 and not set.intersection(*W)
    U=set(V)-{p,x,y};assert len(U)==8 and E&K(U)==K(U)-{edge(u,v)}
    assert all(edge(p,a) in E for a in (*U,x,y))
    assert all(sum(edge(t,a) in E for t in (x,y))==1 for a in U)
    assert z['seams']==[[p,v,y],[p,u,x]]
    h=max(V)+1
    for A,S in zip(W,z['seams'],strict=True):
        assert K(S)<=A
        G=nx.Graph(sorted(A|{edge(h,s)for s in S}))
        assert nx.check_planarity(G)[0]
    return len(V),len(E),list(map(len,W))


def check_compact_overlap_budget():
    C=pentjoin(list(range(5)),list(range(5,10)))
    for s in range(1,10):
        m=max(len(C&K(U))for U in combinations(range(10),s))
        assert 119-2*s-m > 6*(22-s)-12


def main():
    check_compact_overlap_budget()
    print('native opposed-triangle first Ore cap:',check_native_cap(json.loads((ROOT/'native-first-ore-cap.json').read_text())))
    J=json.loads((ROOT/'native-starters.json').read_text())
    for z in J:
        E=check_starter(z);W=list(map(edges,z['pages']));n=z['n'];G=nx.Graph(sorted(E))
        assert not W[0]&W[1] and set.union(*W)==E and all(nx.check_planarity(nx.Graph(sorted(H)))[0]for H in W)
        w=z['nine'];assert len(w)==n and 0<=min(w)<=max(w)<9 and all(w[u]!=w[v]for u,v in E)
        print(f'native starter {n}/{len(E)} on {len(W[0])}+{len(W[1])}, proper nine')
    for f in sorted(ROOT.glob('target-*.json')):
        n,m,sc=check_target(json.loads(f.read_text()))
        print(f'exact {n}/{m}: shared body labels checked, hereditary Euler max {sc}; no full split supplied')


if __name__=='__main__':
    main()
