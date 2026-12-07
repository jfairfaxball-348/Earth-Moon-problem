import itertools as it, json, hashlib
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def e(u,v):return tuple(sorted((u,v)))
def sha(E):return hashlib.sha256(json.dumps(sorted(E),separators=(',',':')).encode()).hexdigest()
def colour(H,k):
    K=max(nx.find_cliques(H),key=len)
    if len(K)>k:return None,0
    C=dict(zip(K,range(len(K))));calls=0
    def dfs():
        nonlocal calls
        calls+=1
        if len(C)==len(H):return C.copy()
        a,u=min([(set(range(k))-{C[w] for w in H[v] if w in C},v) for v in sorted(set(H)-set(C))],key=lambda x:(len(x[0]),-H.degree(x[1]),x[1]))
        for c in sorted(a):
            C[u]=c
            r=dfs()
            if r is not None:return r
            del C[u]
        return None
    return dfs(),calls
def word(c,E,k,n):
    assert len(c)==n and all(0<=x<k for x in c) and all(c[u]!=c[v] for u,v in E)
def planar(W):
    ok,emb=nx.check_planarity(nx.Graph(sorted(W)));assert ok
    emb.check_structure()
    return emb
import gzip,base64
def read(s):return json.loads(gzip.decompress(base64.b64decode((D/s).read_text())))
def chart(r):
    P=[set(map(tuple,w)) for w in r['pages']]
    assert not P[0]&P[1]
    for W in P:planar(W)
    word(r['nine'],P[0]|P[1],9,len(r['map']))
    return P
for r in read('source-17-35.b64')['38_restrictions']:
    P=chart(r);M=set(map(tuple,r['missing']));J=r['map']
    assert len(J)==38 and set(J)==set(range(36)) and sum(map(len,P))==202
    assert not M&(P[0]|P[1]) and P[0]|P[1]|M==set(map(tuple,r['edges']))
    E={e(J[u],J[v]) for u,v in P[0]|P[1]|M};G=nx.Graph(sorted(E))
    assert len(E)==203 and set(G)==set(range(36)) and min(len(set(G[u])&set(G[v])) for u,v in E)>=2
    assert set(it.combinations(range(10),2))-E=={(2,3),(4,5)}
    U=[set(range(27,36)),set(range(10,27))]
    S=[{w for v in u for w in G[v]}-u for u in U]
    assert S==[{0,1,4,5},{1,2,3,8}] and S[0]&S[1]=={1}
    assert all(G.subgraph(s).number_of_edges()==5 for s in S)
    for u,s,p in zip(U,S,[(4,5),(2,3)]):
        X=u|(s-set(p));assert all(any(G.has_edge(v,w) for w in p) for v in X)
        c,n=colour(G.subgraph(X),8);assert c is None;print('donor',p,n)
    c,n=colour(G,10);assert c is not None;word([c[i] for i in range(36)],E,10,36)
    print('row',r['i'],list(map(len,P)),M,sha(E),'ten',''.join(str(c[i]) for i in range(36)),'NONBIPLANAR by separator theorem')
for r in read('source-17-29.b64')['folded']:
    if r['n']!=36:continue
    P=chart(r);J=r['map'];E=set(map(tuple,r['edges']))
    assert len(J)==39 and sum(map(len,P))==203 and {e(J[u],J[v]) for u,v in P[0]|P[1]}==E
    word(r['ten'],E,10,36);print('39-label source lift',list(map(len,P)),sha(E))
