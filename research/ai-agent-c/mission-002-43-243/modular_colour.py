import itertools,json,networkx as nx
def partitions(n):
 if n==0:yield ();return
 for a in partitions(n-1):
  for c in range(max(a,default=-1)+2):yield a+(c,)
def canonical(a):
 m={};return tuple(m.setdefault(x,len(m)) for x in a)
def solve(G, fixed, relations=()):
 V=sorted(G); adj={v:set(G[v]) for v in V};C=dict(fixed);nodes=0
 if any(u in C and v in C and C[u]==C[v] for u,v in G.edges()):return False,0
 def dfs(used):
  nonlocal nodes
  nodes+=1
  for ports,allowed in relations:
   ix=[i for i,v in enumerate(ports) if v in C]
   word=canonical([C[ports[i]] for i in ix])
   if not any(canonical([p[i] for i in ix])==word for p in allowed):return False
  if len(C)==len(V):return True
  best=None
  for v in V:
   if v in C:continue
   forbidden={C[w] for w in adj[v] if w in C}
   if len(forbidden)==9:return False
   key=(len(forbidden),len(adj[v]))
   if best is None or key>best[0]:best=(key,v,forbidden)
  _,v,F=best
  for c in range(min(used+1,9)):
   if c in F:continue
   C[v]=c
   if dfs(max(c+1,used)):return True
   del C[v]
  return False
 return dfs(max(C.values(),default=-1)+1),nodes
for k in range(2):
 d=json.load(open(f'variant{k}.json'));G=nx.Graph(d['edges']);A=set(range(15));D=set(range(26,43));B=set(G)-A-D
 IA={v for v in A if any(w not in A for w in G[v])}|{14};A-=IA;B|=IA
 ID={v for u in D for v in G[u] if v not in D};assert ID<=B
 assert not any(v in D for u in A for v in G[u]);print('interfaces',k,sorted(IA),sorted(ID),flush=True)
 rel=[];rec=[]
 for inner,ports in [(A,tuple(sorted(IA))),(D,tuple(sorted(ID)))]:
  H=G.subgraph(inner|set(ports));words=[];total=0;tests=0
  for p in partitions(len(ports)):
   sat,n=solve(H,dict(zip(ports,p)));total+=n;tests+=1
   if sat:words.append(p)
  print('relation',ports,tests,len(words),total,flush=True);rel.append((ports,words));rec.append(dict(ports=ports,patterns=words,nodes=total,tests=tests))
 sat,n=solve(G.subgraph(B),{},rel);print('full',k,sat,n,flush=True);assert not sat
 json.dump(dict(relations=rec,central_nodes=n,non9=True),open(f'colour-proof{k}.json','w'))
