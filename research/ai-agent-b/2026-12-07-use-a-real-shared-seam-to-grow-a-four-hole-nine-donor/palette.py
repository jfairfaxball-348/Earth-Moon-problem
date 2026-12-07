"""Check explicit planar pages and the arithmetic palette obstruction without a SAT solver."""
import base64, collections, gzip, itertools as it, json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent

def es(U):
    return {tuple(sorted(e))for e in U}

def edge(a,b):return tuple(sorted((a,b)))
def cli(U):return set(it.combinations(sorted(U),2))
def make(n,E):
    H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(sorted(E))
    assert all(0<=a<b<n for a,b in E)
    return H
def sheets(n,A,B):
    assert not A&B
    for W in (A,B):
        ok,R=nx.check_planarity(make(n,W));assert ok
        R.check_structure()
def colour(n,E,c,k):
    assert len(c)==n and set(c)<=set(range(k))
    assert all(c[a]!=c[b]for a,b in E)
def join_pentagon(E,V,k):
    D={e for e in E if set(e)<=set(V)}
    G=nx.Graph(sorted(D));assert set(G)==set(V)
    K={u for u,d in G.degree if d==len(V)-1}; F=G.subgraph(set(V)-K)
    assert len(K)==k and len(F)==5 and len(F.edges)==5 and nx.is_connected(F)
    assert all(d==2 for _,d in F.degree)
    assert D==cli(K)|es(F.edges)|{edge(u,v)for u,v in it.product(K,F)}
def row_nine(D,k):
    if k==11:join_pentagon(D,range(11),6)
    else:
        assert k==19
        Q={f for f in D if max(f)<11}|{(0,2)}
        join_pentagon(Q,range(11),6);assert (0,2)not in D
        # Each deleted edge has endpoints equal in an eight-word, but the final edge
        # is between those two equal-color classes identified at the common vertex 0.
        assert D==(Q-{(0,2)})|(cli((0,*range(11,19)))-{(0,11)})|{(2,11)}
def palette(q):
    """The true probe graph demands 10 - chi(R) colours outside the right palette."""
    n=q['n'];E=es(q['edges']);right=q['right'];probes=q['probes']
    assert (len(right),len(probes)) in ((10,2),(11,2),(9,3),(9,5),(9,7),(10,3))
    assert len(set(right))==len(right) and len(set(probes))==len(probes) and not set(right)&set(probes)
    if 'diamonds' in q.get('right_tag',''):
        K=set(range(7,len(right))); assert set(right)==set(range(len(right)))
        F=(cli((0,1,2,3))-{(0,3)})|(cli((0,4,5,6))-{(0,6)})|{(3,6)}
        assert {f for f in E if set(f)<=set(right)}==F|cli(K)|{edge(u,v)for u,v in it.product(range(7),K)}
        # In a three-word for a diamond its missing edge's endpoints agree.
        # The two equalities at 0 contradict the actual edge 3-6, giving rank four.
        rank=4+len(K)
    else:
        rank=len(right)-2
        join_pentagon(E,right,rank-3)
    assert rank in (7,8)

    D=es(edge(probes[i],probes[(i+1)%len(probes)])for i in range(len(probes)))
    assert D<=E and (len(probes)==2 if rank==8 else len(probes)%2==1)
    A,B=map(es,q['frame_pages']);sheets(n,A,B)
    assert {f for f in E if set(f)<=set(right)}|D<=A|B
    H=A|B; all_e=H.copy()
    for p,rs,d,J in zip(probes,q['reserves'],q['donors'],q['maps'],strict=True):
        k=d['n']-1; U=es(d['edges']); R={f for f in U if max(f)<k}
        row_nine(R,k)
        assert len(J)==len(set(J))==k+1 and J[k]==p
        assert set(rs)=={J[u]for u in d['omit']} and not set(rs)&set(right)
        assert U==R|{edge(u,k)for u in set(range(k))-set(d['omit'])}
        X={edge(J[u],J[v])for u,v in U}
        assert not all_e&X;all_e|=X
        assert all(edge(p,v)in H or all(edge(r,v)in H for r in rs)for v in right)
    assert all_e==E
    # In a hypothetical nine-word a probe cannot use a right colour: its local body
    # is chromatic nine and contains that colour somewhere; adjacency to the probe
    # or to some matching right vertex rules out every one of the body's positions.
    # Rank eight leaves <=1 colour for the edge, or rank seven <=2 for the odd cycle.
    colour(n,E,q['colouring10'],10)
    return E

def draw(z,E):
    n=z['n'];q=z['target'];J=z['quotient_map'];W=list(map(es,(z['edges_part1'],z['edges_part2'])))
    assert len(J)==n and set(J)==set(range(q['n']))
    sheets(n,*W);Y=set.union(*W)
    assert len(Y)==len(E) and E=={edge(J[u],J[v])for u,v in Y}
    colour(n,Y,z['colouring9'],9)
    return J,W,Y
def direct(z):
    q=z['target'];E=palette(q);J,W,Y=draw(z,E)
    assert all(J.count(p)==1 for p in q['probes'])
    print('nonclique rank-eight' if q.get('right_rank',len(q['right'])-2)==8 else 'nonclique rank-seven',q['n'],len(E),'physical',len(J),list(map(len,W)), 'actual probes',q['probes'])
def overlap(z):
    q=z['target'];p=q['parent'];R=palette(p);M=q['homomorphism'];E=es(q['edges'])
    assert set(M)==set(range(q['n'])) and len(M)==p['n']
    assert E=={edge(M[u],M[v])for u,v in R}
    assert all(u!=v for u,v in E)
    v=q['shared'];a,b=q['merged'];assert [x for x,z in enumerate(M)if z==v]==sorted((a,b))
    J,W,Y=draw(z,E); colour(q['n'],E,q['colouring10'],10);h=z['actual_common_donor_vertex'];assert J[h]==v
    G=nx.Graph(Y)
    L=[set(M[u]for u in p['maps'][j]if u not in [a,b,*p['probes'],*p['right']])for j in q['donor_ids']]
    assert all(any(J[u]in S for u in G[h])for S in L)
    pp=[M[u]for u in p['probes'] if J.count(M[u])==1];assert pp==z['real_probes']
    for i,u in zip(q['donor_ids'],(a,b),strict=True):
        assert edge(p['probes'][i],u) in R and edge(M[p['probes'][i]],v) in E
    assert J.count(v)==1
    print('safe real body overlap' ,q['n'],len(E),'physical',len(J),list(map(len,W)),'actual probes',pp)
def marker(z):
    A,B=map(es,z['pages']);V=A|B;f=tuple(z['real_edge']);j=z['real_sheet']
    assert len(V)==59 and f[0]==z['probe']==0 and f in (A,B)[j] and f not in (A,B)[j^1]
    assert {u for u in range(1,12)if edge(0,u)not in V}==set(z['residuals'])
    join_pentagon(V,range(1,12),6)
    sheets(12,A,B);colour(12,V,z['colours'],9)
    ok,R=nx.check_planarity(make(12,(A,B)[j^1]|{f}));assert ok;R.check_structure()
    print('literal probe neighbour and opposite cofacial marker',f,j)
def seam_triangle(z):
    overlap(z)
    q=z['target'];p=q['parent'];J=z['quotient_map'];M=q['homomorphism']
    assert z['real_probes']==[M[v]for v in p['probes']]
    a,b=[J.index(M[p['probes'][i]])for i in q['donor_ids']]
    K=cli((a,b,z['actual_common_donor_vertex']))
    assert any(K<=es(z[f'edges_part{k}'])for k in (1,2))
    print('both actual probe contacts in one real shared triangle')
if __name__=='__main__':
    bundle=json.loads(gzip.decompress(base64.b64decode((P/'nonclique-palette.json.gz.b64').read_text())))
    for z in bundle['direct']:direct(z)
    for z in bundle.get('overlap',[]):seam_triangle(z)
    for z in bundle.get('markers',[]):marker(z)
