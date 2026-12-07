"""Literal checks for the separator exclusion. Mathematical proof in README.md."""
import hashlib,json,pathlib,networkx as nx
P=pathlib.Path(__file__).parent
D=json.loads((P/'target52.json').read_text())
n=D['n']; E=list(map(tuple,D['edges']))
G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(E)
assert n==52 and len(E)==299 and E==sorted(set(E)) and all(0<=u<v<n for u,v in E)
h=hashlib.sha256(json.dumps(E,separators=(',',':')).encode()).hexdigest()
assert h=='d77b7d15165b152b739ea265f2a57f11ce35a6168fc1e5ad0ab9e3a937d614d5'
A,B=[set(map(tuple,p)) for p in D['pages']]
assert [len(A),len(B)]==[145,144] and not A&B and A|B<=set(E)
assert sorted(set(E)-A-B)==list(map(tuple,D['missing']))
for c,k,es in [(D['ten'],10,E),(D['nine'],9,A|B)]:
    assert len(c)==n and set(c)==set(range(k)) and all(c[u]!=c[v] for u,v in es)
rot=[]; obs=[]
for i,pg in enumerate([A,B]):
    H=nx.Graph(); H.add_nodes_from(range(n)); H.add_edges_from(pg)
    ok,emb=nx.check_planarity(H); assert ok; emb.check_structure()
    rot.append({v:list(emb.neighbors_cw_order(v)) for v in H})
    for e in D['missing']:
        H.add_edge(*e); ok,K=nx.check_planarity(H,counterexample=True); H.remove_edge(*e)
        assert not ok
        obs.append({'page':i,'edge':e,'kuratowski':sorted(tuple(sorted(f)) for f in K.edges())})
def kcolor(H,k):
    K=max(nx.find_cliques(H),key=len); nodes=0
    if len(K)>k:return False,1
    C=dict(zip(sorted(K),range(len(K))))
    def visit():
        nonlocal nodes
        nodes+=1
        if len(C)==len(H):return True
        u,F=max(((v,{C[w] for w in H[v] if w in C}) for v in H if v not in C),key=lambda t:(len(t[1]),H.degree(t[0]),-t[0]))
        for c in range(min(k,len(set(C.values()))+1)):
            if c not in F:
                C[u]=c
                if visit():return True
                del C[u]
        return False
    return visit(),nodes
receipts=[]
for X,p in [(set(range(26,43))|{3,4},(13,14)),(set(range(43,52))|{2,17},(7,14))]:
    assert all(any(G.has_edge(v,w) for w in p) for v in X)
    sat,nodes=kcolor(G.subgraph(X),8); assert not sat
    receipts.append({'donor':sorted(X),'probe':p,'nodes':nodes})
H=G.subgraph(range(26)).copy(); H.add_edges_from([(13,14),(7,14)])
sat,nodes=kcolor(H,9); assert not sat
receipts.append({'central':list(range(26)),'nodes':nodes,'edges':H.number_of_edges()})
S={2,7,14,17}; U=set(range(43,52)); R=set(G)-S-U
assert U and R and not any(G.has_edge(u,v) for u in U for v in R)
assert {tuple(sorted(e)) for e in G.subgraph(S).edges()}=={(2,7),(2,14),(2,17),(7,17)}
assert set(G[28])&set(G[39])=={13} and G.has_edge(28,39)
quads=sorted((28,a,b,39) for a in G[28] if a!=39 for b in G[a] if b in G[39] and b not in (28,a) and a!=39)
assert len(quads)==10 and all(len(set(q))==4 and not set(q)&(S|U) for q in quads)
receipt={'hash':h,'n':n,'edges':len(E),'native_pages':[len(A),len(B)],'colour_checks':receipts,'separator':sorted(S),'private':sorted(U),'weak_edge':[28,39],'quadrilaterals':quads,'single_insertions_possible':0}
for name,data in [('receipt52.json',receipt),('rotations52.json',rot),('obstructions52.json',obs)]:
    (P/name).write_text(json.dumps(data,indent=2))
print(json.dumps(receipt,indent=2))
