"""Independent replay; only networkx, not the search or its SAT encoding."""
import itertools,json
from pathlib import Path
import networkx as nx

p=Path(__file__).resolve().parent
z=json.loads((p/'control.json').read_text())
P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
n=z['n'];assert n==52 and sum(map(len,P))==291 and not P[0]&P[1]
def graph(n,E):
 g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(E);return g
def proper(c,E,k):
 return min(c)>=0 and max(c)<k and all(c[u]!=c[v]for u,v in E)
for W in P:
 g=graph(n,W);ok,R=nx.check_planarity(g);assert ok;R.check_structure()
E=P[0]|P[1]
Q=[set(map(tuple,W))for W in z['unit_pages']];H=Q[0]|Q[1]
assert not Q[0]&Q[1] and len(H)==59 and all(nx.check_planarity(graph(12,W))[0]for W in Q)
a,b,c=z['unit_ports'];assert (a,b,c)==(0,10,11)
def words(edges):
 def rec(w):
  u=len(w)
  if u==12:
   yield w;return
  for j in range(min(9,max(w,default=-1)+2)):
   if all(w[v]!=j for v in range(u)if (v,u)in edges):yield from rec(w+[j])
 return list(rec([]))
W=words(H)
assert len(W)==6 and W==z['unit_partitions']
assert all(w[a]!=w[c] and w[b] in (w[a],w[c])for w in W)
assert {w[b]==w[a] for w in W}=={True,False}
for e in H:
 assert any(w[a]==w[c] or w[b] not in (w[a],w[c])for w in words(H-{e}))
T=z['maps'];uv=z['shared_anchors'];V=z['two_choice_outputs']
assert len(T)==len(V)==5 and uv==[0,1]
k=lambda u,v:tuple(sorted((u,v)))
glue=lambda R:set().union(*[{k(m[u],m[v])for u,v in H}for m in R])
assert glue(T)==E and all(len(set(m))==12 and set([m[a],m[c]])==set(uv) and m[b]==j for m,j in zip(T,V,strict=True))
assert all(set(m)&set(q)==set(uv)for m,q in itertools.combinations(T,2))
assert set().union(*map(set,T))==set(range(n))
F={tuple(w):c for w,c in z['phase_projection']}
assert set(F)==set(itertools.product((0,1),repeat=5))
for w,v in F.items():
 assert len(v)==n and proper(v,E,9) and [v[u]for u in uv]==uv and tuple(v[u]for u in V)==w
print('Physical carrier:',n,len(E),'with 32 distinct whole-graph lifts of the five binary phases.')
for q in (3,5):
 r=json.loads((p/f'abstract-cycle-{q}.json').read_text())
 U=V[:q];N=r['n'];J=set(map(tuple,r['edges']));C=set(map(tuple,r['cycle_edges']))
 assert N==10*q+2 and r['unit_maps']==T[:q] and r['phase_outputs']==U and r['shared_anchors']==uv
 assert C=={k(u,v)for u,v in zip(U,U[1:]+U[:1],strict=True)} and q%2 and len(C)==q
 assert J==glue(T[:q])|C and not glue(T[:q])&C and len(J)==59*q+1
 assert len(r['colouring10'])==N and proper(r['colouring10'],J,10)
 assert not any(len(k0)>8 for k0 in nx.find_cliques(graph(N,J)))
 # The verified unit relation forces all cycle vertices into the same
 # two anchor colours, and the odd cycle cannot use just two colours.
 print('Abstract exact ten:',N,len(J),'with clique number at most 8. No claimed geometric split.')
