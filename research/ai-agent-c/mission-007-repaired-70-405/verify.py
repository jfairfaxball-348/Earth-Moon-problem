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
import collections
z=json.loads((D/'source.json').read_text());q=z['target'];J=z['quotient_map']
P=[set(map(tuple,z[k])) for k in ('edges_part1','edges_part2')]
E=set(map(tuple,q['edges']));G=nx.Graph(sorted(E));assert set(G)==set(range(70)) and len(E)==405 and len(J)==76 and set(J)==set(G)
assert not P[0]&P[1] and list(map(len,P))==[205,200]
assert {e(J[u],J[v]) for p in P for u,v in p}==E
for p in P:planar(p)
word(z['colouring9'],P[0]|P[1],9,76);word(q['colouring10'],E,10,70)
assert min(len(set(G[u])&set(G[v])) for u,v in E)==2
assert sha(E)=='16ac6d6ee1351c6ec5823f0e49612be7e76668c6fe1607f085f82fe387ac3e8a'
F=set(it.combinations(range(10),2));assert F-E==set(map(tuple,q['gaps']))
S=[];U=[]
for t in q['tiles']:
    I=t['image'];p=[I[i] for i in t['ports']];s=set(p+t['guards']);u=set(I)-s
    S.append(s);U.append(u)
    assert {w for v in u for w in G[v]}-u==s
    X=set(I)-set(p);assert all(any(G.has_edge(v,w) for w in p) for v in X)
    c,n=colour(G.subgraph(X),8);assert c is None;print('donor',len(X),n)
assert S==[{0,1,4,7},{3,4,7,8},{1,2,7,8},{0,4,7,8}]
assert sum(map(len,U))==len(set.union(*U))==60
aliases=[36,37,55,56,74,75]
for v in aliases:
    m={v:J[v]};W=[{e(m.get(a,a),m.get(b,b)) for a,b in p} for p in P]
    for p in W:
        ok,K=nx.check_planarity(nx.Graph(sorted(p)),counterexample=True);assert not ok
    print('direct fold fails both sheets',v,J[v])
for key,r in json.loads((D/'results.json').read_text()).items():
    m=dict(r['folds']);W=[set(map(tuple,p)) for p in r['pages']];M=set(map(tuple,r['missing']))
    assert not W[0]&W[1] and not M&(W[0]|W[1])
    target={e(m.get(a,a),m.get(b,b)) for p in P for a,b in p}
    assert W[0]|W[1]|M==target and len(target)==405
    for p in W:planar(p)
    print('mask',key,76-len(m),list(map(len,W)),len(M))
F=sorted(F);bit={f:1<<i for i,f in enumerate(F)}
actual=sum(bit[f] for f in F if f in E);missing=((1<<45)-1)^actual
C=[sorted({sum(bit[e(a[i],a[(i+1)%k])] for i in range(k)) for k in (3,4) for a in it.permutations(sorted(s),k)}) for s in S]
assert list(map(len,C))==[7]*4
def cost(a,b):return (a&b&actual).bit_count()+(a&missing).bit_count()+(b&missing).bit_count()
stats=collections.Counter()
def visit(i,a,b,x,y):
    c=cost(a,b);l=(x.bit_count()+1)//2+(y.bit_count()+1)//2
    if c+l>3:return
    if i==4:stats[c,l,x,y]+=1;return
    for u,v in it.product([0]+C[i],repeat=2):visit(i+1,a|u,b|v,x|((not u)<<i),y|((not v)<<i))
visit(0,0,0,0,0)
assert sum(stats.values())==352 and all(k[1]>=2 for k in stats)
print('relaxed options',sum(stats.values()),'minimum crossing fills',min(k[1] for k in stats))
