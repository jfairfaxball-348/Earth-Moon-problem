"""Three-donor palette proof with a single shared borrow/output label."""
import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def es(W):return {e(*f)for f in W}
def K(W):return {e(u,v)for u,v in it.combinations(W,2)}
def read(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))
def donor(D,n):
    Q={f for f in D if max(f)<11}|{(0,2)}
    G=nx.Graph(sorted(Q));U={u for u,k in G.degree if k==10};V=G.subgraph(set(G)-U)
    assert len(U)==6 and len(V)==5 and nx.is_connected(V)and all(k==2 for u,k in V.degree)
    F=(Q-{(0,2)})|(K([0,*range(11,19)])-{(0,11)})|{(2,11)}
    if n==27:F=(F-{(2,11)})|(K([11,*range(19,27)])-{(11,19)})|{(2,19)}
    assert n in (19,27) and F==D
def verify(z):
    q=z['target'];n=q['n'];E=es(q['edges']);T=q['colouring10'];L=q['left'];R=q['right'];b=q['borrow'];U=q['guards']
    S=[es(H)for H in q['frame_pages']];X=set.union(*S)
    assert len(L)==5 and len(R)==8 and len(set(L+R))==13 and b in R and len({p for p,r in U})==3
    assert not S[0]&S[1]and K(L)|K(R)<=X and set(q['frame'])==set(L+R+[r for p,r in U])
    for G,W,H,(p,r),gg,rr in zip(q['donors'],q['maps'],q['rows'],U,q['borrow_local_pair'],q['reserve_local'],strict=True):
        D=es(G);m=len(W)-1;donor(D,m)
        assert p in L and p not in R and r not in L+R and W[m]==p
        x=set(gg);y=set(rr);assert x.isdisjoint(y) and len(x)==2 and all(W[v]==b for v in x) and all(W[v]==r for v in y)
        assert len(set(W))==m+1-(len(x)-1)-(len(y)-1)
        assert all(e(p,v)in X or e(r,v)in X for v in R if v!=b)
        assert all(W[a]!=W[b]for a,b in D)
        A={e(W[a],W[b])for a,b in D}|{e(p,W[u])for u in set(range(m))-x-y}
        assert A==es(H)
        X|=A
    if 'private_triangle' in q:
        C=q['private_triangle'];assert len(set(C))==3
        pool=[set(W)-set(q['frame'])for W in q['maps']]
        assert all(sum(v in A for v in C)==1 for A in pool) and all(e(b,v)in X for v in C)
        assert X==es(q['nominal_edges'])
        X|=K(C)
        F=z['physical_corners'];j=z['physical_guard'];J0=z['quotient_map']
        assert {J0[v]for v in F}==set(C)and J0[j]==b
        A=es(z['edges_part1']+z['edges_part2'])
        assert K(F)<=A and sum(e(j,u)in A for u in F)==z['real_guard_contacts']
    assert X==E and len(T)==n and set(T)<=set(range(10)) and all(T[u]!=T[v]for u,v in E)
    J=z['quotient_map'];W=[es(z[f'edges_part{i}'])for i in (1,2)];c=z['colouring9'];m=z['n']
    assert len(J)==m and set(J)==set(range(n)) and not W[0]&W[1]and sum(map(len,W))==len(E)
    assert {e(J[u],J[v])for F in W for u,v in F}==E and len(c)==m and set(c)<=set(range(9))
    for F in W:
        G=nx.Graph(sorted(F));G.add_nodes_from(range(m));a,R0=nx.check_planarity(G);assert a;R0.check_structure()
        assert all(c[u]!=c[v]for u,v in F)
    print(n,len(E),'exact ten;',m,list(map(len,W)),'physical proper nine;',J.count(b),'physical borrow/output labels')
if __name__=='__main__':
    for f in sorted(P.glob('actual-*.json.gz.b64')):verify(read(f))
