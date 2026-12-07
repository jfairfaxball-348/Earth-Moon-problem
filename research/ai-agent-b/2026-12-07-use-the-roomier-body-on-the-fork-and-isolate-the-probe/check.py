"""Recheck the exact colour proofs and geometric constraints of the larger chart."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
u=runpy.run_path(str(P.parent/'2026-12-07-dock-the-real-probes-on-a-shared-private-triangle'/'check.py'))
e,es,join=map(u.get,('edge','es','join_pentagon'))
def load(path):return json.loads(gzip.decompress(base64.b64decode(path.read_text())))
def donor(z,charts):
    p=z['probe'];U=set();M=[]
    for a,d,m in zip(charts,z['deleted_edges_local'],z['maps'],strict=True):
        F=es(g for W in a['pages']for g in W);join(F,range(1,12),6)
        G=nx.Graph(g for g in F if min(g)>0)
        assert len(F)==59 and e(*d) in F and all(G.degree[x]==10 for x in d)
        assert len(set(m))==len(m)==12 and m[0]==p
        U|={e(m[x],m[y])for x,y in F-{e(*d)}}
        M.append((set(m),m[d[0]],m[d[1]]))
    assert M[0][1]==M[1][1] and M[0][0]&M[1][0]=={p,M[0][1]}
    b=e(M[0][2],M[1][2]);assert b==tuple(z['bridge'])
    assert es(z['edges'])==U|{b} and len(U|{b})==116
    # Both missing-edge tip equalities in eight colours contradict the bridge.
    return U|{b},M[0][0],M[1][0]
def full(z,pairs):
    q=z['target'];E=es(q['edges']);J,W,Y=u['draw'](z,E)
    R=set(q['right']);ps=q['probes'];assert R==set(range(11)) and q['right_rank']==8 and len(ps)==2
    K=set(range(7,11));cl=u['cli']
    D=(cl((0,1,2,3))-{(0,3)})|(cl((0,4,5,6))-{(0,6)})|{(3,6)}
    assert {f for f in E if set(f)<=R}==D|cl(K)|{e(v,w)for v,w in it.product(range(7),K)}
    # The eight required colours arise from the distinct colours on K4
    # and the four-colour diamond tip prohibition.
    for p,r,L,a,pair in zip(ps,q['reserves'],q['maps'],q['donors'],pairs,strict=True):
        F=es(a['edges']);n=a['n'];H={f for f in F if max(f)<n-1}
        if pair is None:
            assert n==12;join(H,range(11),6)
        else:
            z0,charts=pair;F0,*_=donor(z0,charts);assert F==F0
        assert len(set(L))==len(L)==n and L[n-1]==p
        assert {L[i]for i in a['omit']}==set(r)
        assert F==H|{e(i,n-1)for i in set(range(n-1))-set(a['omit'])}
        assert {e(L[i],L[j])for i,j in F}<=E
        assert all(e(v,p)in E or all(e(v,t)in E for t in r)for v in R)
    assert e(*ps)in E and all(J.count(p)==1 for p in ps)
    u['colour'](q['n'],E,q['colouring10'],10)
    print('rank-eight right fork with roomier actual donor',q['n'],len(E),len(J),list(map(len,W)))
def correction(z,row,charts):
    q=z['target'];E=es(q['edges']);_,W,Y=u['draw'](z,E);u['colour'](q['n'],E,q['colouring10'],10)
    assert (q['n'],len(E))==(33,183)
    R=set(q['right']);L=q['donor_map'];p=q['probe'];LL=set(L);AA,aa,bb=donor(row,charts)
    assert L[-1]==p and len(LL)==22 and not LL&R
    r={f for f in E if set(f)<=R|{p}}
    join(r,R,6)
    G=nx.Graph(r);U={v for v in R if G.subgraph(R).degree[v]==10};miss={v for v in R if e(p,v) not in r}
    assert len(r)==59 and len(miss)==2 and len(miss&U)==1
    g=next(iter(miss&U));v=next(iter(miss-U))
    assert any(len(t)==9 for t in nx.find_cliques(nx.Graph(r|{e(p,g)})))
    D=r|{e(p,v)};B=U|{p};C=R-U
    assert D==u['cli'](B)-{e(p,g)}|{e(i,j)for i,j in it.product(B,C)}|{f for f in r if set(f)<=C}
    F={e(L[i],L[j])for i,j in AA};assert len(F)==116
    assert all(len({f for f in AA if set(f)<=A})==58 for A in (aa,bb))
    slots=set(q['reserves']);assert slots=={L[i]for i in row['omit']} and len(slots)==4
    assert E==r|F|{e(x,y)for x,y in it.product(miss,slots)}
    # Each 12/58 lobe prevents p being isolated on either sheet (27+30 < 58).
    # Each 22/116 whole-left sheet has >=56 edges: p's component misses at most
    # one vertex. A bridge from its component to either right miss would insert
    # a prohibited edge by same-sheet path contraction. Four reserves cannot
    # all use the at most two vertices outside the p components.
    print('closed original rank-nine-plus-one 33/183; full proper-nine lift unchanged')
if __name__=='__main__':
    D=load(P/'roomy-and-closure.json.gz.b64')
    for z,pairs in D['positives']:full(z,pairs)
    correction(*D['correction'])
