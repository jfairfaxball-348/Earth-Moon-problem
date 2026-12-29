import networkx as nx,itertools as it,json
from collections import defaultdict
def canonical(gs):
 buckets=defaultdict(list)
 for g in gs:
  key=(len(g),g.number_of_edges(),nx.weisfeiler_lehman_graph_hash(g))
  if all(not nx.is_isomorphic(g,h) for h in buckets[key]):buckets[key].append(g)
 return [g for v in buckets.values() for g in v]
def join(g,n,typ,v):
 h=g.copy();s=[v]+list(range(len(g),len(g)+n-1));h.add_nodes_from(s)
 h.add_edges_from(it.combinations(s,2) if typ=='K' else zip(s,s[1:]+s[:1]))
 return h if max(dict(h.degree()).values())<=7 else None
con={1:[nx.empty_graph(1)]};forest={1:con[1]}
for n in range(2,11):
 cand=[]
 for t in range(2,n+1):
  for typ in (['K']if t<=6 else[])+(['C']if t>=5 and t%2 else[]):
   for g in con[n-t+1]:
    for v in g:
     h=join(g,t,typ,v)
     if h is not None:cand.append(h)
 con[n]=canonical(cand)
 cand=list(con[n])
 for m in range(1,n):
  for g in con[m]:
   for h in forest[n-m]:cand.append(nx.disjoint_union(g,h))
 forest[n]=canonical(cand)
 print(n,len(con[n]),len(forest[n]),flush=True)
def code(g):
 n=len(g)
 return sum((1<<i) for i,(a,b) in enumerate(it.combinations(range(n),2)) if g.has_edge(a,b))
B=[]
for g in nx.graph_atlas_g():
 if len(g)!=6:continue
 if not any(g.subgraph(c).number_of_edges()-len(c)>=3 for c in nx.connected_components(g)):continue
 B.append((code(g),g.number_of_edges()))
L=[(code(g),g.number_of_edges(),nx.number_connected_components(g)) for g in forest[10] if not nx.is_connected(g) and g.number_of_edges()>=12]
print('B',len(B),'L',len(L),'jobs',sum(0<=el-4-eb<=14 for _,eb in B for _,el,_ in L),flush=True)
json.dump(dict(B=B,L=L),open('denseb6_atlas.json','w'))
