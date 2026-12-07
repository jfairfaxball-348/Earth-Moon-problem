"""Reconstruct both native six-hue palettes and their verified complementary isolates."""
import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(v,w):return tuple(sorted((v,w)))
def es(F):return {e(*f)for f in F}
def myc(E,n):return E|{e(v,n+w)for f in E for v,w in (f,f[::-1])}|{(n+v,2*n)for v in range(n)}
def graph6(name):
    if name=='K1_join_double_Mycielski_C5':
        C=es((v,(v+1)%5)for v in range(5));M=myc(C,5);N=myc(M,11)
        # Recolour each original vertex in the apex colour by its own clone.
        # Every Mycielski step raises the chromatic number by one and preserves
        # triangle-freeness. The universal vertex raises it once more.
        return N|{(u,23)for u in range(23)},24,3
    if name=='Hajos_pair_of_K6':
        A=set(range(6));B={0,6,7,8,9,10}
        # In a five-word each deleted-edge pair of its K6 would match;
        # the new edge between the outer deleted endpoints forbids equality.
        return (es(it.combinations(A,2))-{(0,1)})|(es(it.combinations(B,2))-{(0,6)})|{(1,6)},11,5
    raise AssertionError(name)
def read():
    return json.loads(gzip.decompress(base64.b64decode((P/'quiet-six-hue-right-atlases.json.gz.b64').read_text())))
def verify(z):
    E,n,k=graph6(z['root']);assert es(z['edges'])==E and n==z['n'];assert len(z['colouring6'])==n and all(0<=c<6 for c in z['colouring6'])
    assert all(z['colouring6'][u]!=z['colouring6'][v]for u,v in E)
    G=nx.Graph(sorted(E));assert max(map(len,nx.find_cliques(G)))==k==z['max_clique']
    x=0
    for W in z['drawings']:
        S,T=map(es,W);assert not S&T and S|T==E and len(S)+len(T)==sum(map(len,W))
        for F in (S,T):
            G=nx.Graph(sorted(F));G.add_nodes_from(range(n));ok,rot=nx.check_planarity(G);assert ok;rot.check_structure()
        if all(set(range(n))-{v for f in F for v in f}for F in (S,T)):x+=1
    print('native six-hue',z['root'],n,len(E),'clique',k,'splits',len(z['drawings']),'complementary quiet',x)
    return x
if __name__=='__main__':
    for z in read():verify(z)
