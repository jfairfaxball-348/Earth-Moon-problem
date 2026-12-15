"""Independent finite seven-colour contradiction on the isolated hybrid hexad."""
import json,itertools,networkx as nx
D=json.load(open('double-cover82-best.json'));W=json.load(open('double82-profiles.json'))
N=17;T=D['guards'];E=set(map(tuple,D['edges']));F={e for e in E if e[1]<N}
H=nx.Graph();H.add_nodes_from(range(N));H.add_edges_from(sorted(F))
S={g:set(u for u,v in E if v==g)for g in T}
A=[set(H)-set.union(*(S[g]for g,a in zip(T,T0)if a==str(c)))for c in (0,1) for T0 in ['001101']]
assert A==[{2,7,8},{10,11,12,16}] and all(set(itertools.combinations(sorted(q),2))<=F for q in A)
def exact7(X):
 W=max(nx.find_cliques(X),key=lambda c:(len(c),sorted(c)))
 if len(W)>7:return False,0
 B={u:1<<i for i,u in enumerate(sorted(W))};U=set(X)-set(W);calls=0;full=(1<<7)-1
 def available(u):
  a=0
  for v in X[u]:a|=B.get(v,0)
  return full^a
 def go():
  nonlocal calls
  calls+=1
  if not U:return True
  q,u=min(((available(v),v)for v in U),key=lambda x:(x[0].bit_count(),-len(X[x[1]]),x[1]))
  if not q:return False
  U.remove(u)
  while q:
   B[u]=q&-q;q^=B[u]
   if go():return True
  del B[u];U.add(u);return False
 return go(),calls
proof=[]
for x,y in itertools.product(*[sorted(q)for q in A]):
 X=H.copy();X.remove_nodes_from([x,y]);ok,t=exact7(X);assert not ok
 proof.append((x,y,t))
print('hybrid seven-colour residuals:',proof,'total states',sum(z[-1]for z in proof))
