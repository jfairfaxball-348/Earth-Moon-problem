import hashlib,itertools,json,pathlib,networkx as nx
P=pathlib.Path(__file__).parent
D=json.loads((P/'target.json').read_text()); n=D['n']; E=set(map(tuple,D['edges'])); G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
assert n==36 and len(E)==len(D['edges'])==203 and all(0<=u<v<n for u,v in E)
h=hashlib.sha256(json.dumps(sorted(E),separators=(',',':')).encode()).hexdigest();assert h=='480079f50d159e1742f97459c1cb11e3976b1d36fb9399462858fceac4efcb37'
A,B=[set(map(tuple,p)) for p in D['pages']];assert len(A)==101 and len(B)==95 and not A&B and A|B<=E
for word,k,edges in [(D['ten'],10,E),(D['native_nine'],9,A|B)]:
 assert len(word)==n and set(word)==set(range(k)) and all(word[u]!=word[v] for u,v in edges)
rot=[]; obs=[]; M=sorted(E-A-B)
for i,page in enumerate([A,B]):
 H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(page);ok,emb=nx.check_planarity(H);assert ok;emb.check_structure();rot.append({str(v):list(emb.neighbors_cw_order(v)) for v in H})
 for edge in M:
  H.add_edge(*edge);ok,K=nx.check_planarity(H,counterexample=True);H.remove_edge(*edge);assert not ok
  assert edge in {tuple(sorted(e)) for e in K.edges()};obs.append({'edge':edge,'page':i,'kuratowski':sorted(tuple(sorted(e)) for e in K.edges())})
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
frame=set(range(10));gaps={(2,3),(4,5)};assert set(itertools.combinations(range(10),2))-set(G.subgraph(frame).edges())==gaps
receipt=[]
for X,p in [(set(range(10,27))|{7,9},(4,5)),(set(range(27,36))|{7,9},(2,3))]:
 assert all(any(G.has_edge(v,w) for w in p) for v in X)
 sat,nodes=kcolor(G.subgraph(X),8);assert not sat;receipt.append({'vertices':sorted(X),'probe':p,'8_colour_search_nodes':nodes})
assert not set(G[12])&set(G[23]);assert (12,23) in E
(P/'rotations.json').write_text(json.dumps(rot));(P/'obstructions.json').write_text(json.dumps(obs));(P/'receipt.json').write_text(json.dumps({'hash':h,'missing':M,'donors':receipt,'triangle_free_edge':[12,23],'neighbours12':sorted(G[12]),'neighbours23':sorted(G[23])},indent=2));print((P/'receipt.json').read_text())
