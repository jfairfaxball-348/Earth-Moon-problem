"""Verify the three-probe rank-seven mix and genuine donor batches at one actual probe."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
helper=runpy.run_path(str(P.parent/'2026-12-07-use-the-roomier-body-on-the-fork-and-isolate-the-probe'/'check.py'))
u=helper['u'];donor=helper['donor'];e,es,join=map(u.get,('edge','es','join_pentagon'))
def lower_fork(q,templates):
    E=es(q['edges']);R=set(q['right']);ps=q['probes'];cl=u['cli']
    assert R==set(range(10)) and q['right_rank']==7 and len(ps)==3
    K=set(range(7,10));D=(cl((0,1,2,3))-{(0,3)})|(cl((0,4,5,6))-{(0,6)})|{(3,6)}
    assert {f for f in E if set(f)<=R}==D|cl(K)|{e(v,w)for v,w in it.product(range(7),K)}
    # A proper three-word forces 0=3 and 0=6 on the two diamonds,
    # contrary to their bridge. K3 adds three more mandatory colours.
    assert cl(ps)<=E
    for p,r,L,b,template in zip(ps,q['reserves'],q['maps'],q['donors'],templates,strict=True):
        W=es(b['edges']);N=b['n'];H={f for f in W if max(f)<N-1}
        if template is None:
            assert N==12;join(H,range(11),6)
        else:assert W==donor(*template)[0]
        assert len(set(L))==len(L)==N and L[-1]==p and {L[u]for u in b['omit']}==set(r)
        assert W==H|{e(v,N-1)for v in set(range(N-1))-set(b['omit'])}
        assert {e(L[v],L[w])for v,w in W}<=E
        assert all(e(p,v)in E or all(e(v,w)in E for w in r)for v in R)
    u['colour'](q['n'],E,q['colouring10'],10)
    return E
def literal_rank_seven(z,templates):
    q=z['target'];E=lower_fork(q,templates);J,W,Y=u['draw'](z,E)
    assert all(J.count(p)==1 for p in q['probes'])
    print('roomier three-probe fork',q['n'],len(E),len(J),list(map(len,W)))
def batch_source(z,template):
    E=es(z['edges']);R=set(range(21));p=21
    L=donor(*template)[0]
    assert {f for f in E if set(f)<=R}=={f for f in L if max(f)<21}
    X,Y=z['targets'];assert not set(X)&set(Y)
    G=[{8},set(X),set(Y)];F={int(k):v for k,v in z['first_map'].items()};A={int(k):v for k,v in z['compact_map'].items()};B={int(k):v for k,v in z['roomy_map'].items()}
    assert F[11]==p and F[12]==8 and A[0]==B[21]==p
    T={v for v in R if e(p,v)not in E};assert set.union(*G)==T and sum(map(len,G))==len(T)
    first=es(f for W in z['first_pages']for f in W);second=es(f for W in z['compact_pages']for f in W)
    join(first,range(11),6);join(second,range(1,12),6)
    assert {e(F[u],F[v])for u,v in first}|{e(A[u],A[v])for u,v in second}|{e(B[u],B[v])for u,v in L}<=E
    D=[set(F[u]for u in range(11)),set(A[u]for u in range(1,12)),set(B[u]for u in range(21))]
    M=[{u for u in d if e(p,u)not in E}for d in D]
    for d,b in zip(M,G,strict=True):
        assert d and {e(u,v)for u,v in it.product(d,b)}<=E
    u['colour'](z['n'],E,z['ten'],10)
    J=z['map'];W=list(map(es,z['pages']));Q=set.union(*W)
    u['sheets'](len(J),*W);u['colour'](len(J),Q,z['nine'],9)
    assert len(Q)==len(E) and E=={e(J[u],J[v])for u,v in Q}
    assert all(J.count(v)==1 for v in set(F.values())|set(z['guards']))
    print('replayed A rank-nine right and designated cover batches',z['n'],len(E),len(J),list(map(len,W)))
    return E,D,M
if __name__=='__main__':
    D=json.loads(gzip.decompress(base64.b64decode((P/'roomy-batches-checks.json.gz.b64').read_text())))
    for z,t in D['fork']:literal_rank_seven(z,t)
    batch_source(*D['agent_a'])
