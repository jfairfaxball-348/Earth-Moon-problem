"""Replay literal Kempe origins, list exclusions, and both planar rotations."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
load=lambda p:json.loads(p.read_text())
a=load(D.parent/'2026-12-06-eighteen-live-palette-repair'/'control.json')
b=load(D.parent/'2026-12-06-fifty-two-live-palette-redraw'/'control.json')
z=load(D/'control.json')
n=z['n'];B=z['routed_bank'];U=set(B)

def norm(C):
 form={};return tuple(form.setdefault(x,len(form))for x in C)
def ed(u,v):return tuple(sorted((u,v)))
def pages(q):
 P=[]
 for j in (1,2):
  L=list(map(tuple,q[f'edges_part{j}']));assert len(L)==len(set(L))and all(0<=u<v<n for u,v in L)
  H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(L)
  good,R=nx.check_planarity(H);assert good;R.check_structure();P.append(set(L))
 assert not P[0]&P[1]
 return P[0]|P[1]
def proper(c,E):
 assert len(c)==n and all(h in range(9)for h in c)and all(c[u]!=c[v]for u,v in E)
def list_proof(E,T,c):
 S=set(T);proper(c,{e for e in E if not S&set(e)})
 L=[set(range(9))-{c[v]for v in range(n)if v not in S and ed(u,v)in E}for u in T]
 I={u:i for i,u in enumerate(T)}
 J=[(I[u],I[v])for u,v in E if {u,v}<=S]
 assert all(any(x[u]==x[v]for u,v in J)for x in itertools.product(*(sorted(p)for p in L)))
 return tuple(sorted(sum(1<<i for i,r in enumerate(L)if h not in r)for h in range(9)))
E0,E1,E=map(pages,(a,b,z))
assert n==95 and min(sum(u in e for e in E)for u in range(n))>=9
assert B==b['routed_bank']==[90,91,92,93,94]
for p,Q in zip((a,b,z),(E0,E1,E)):proper(p['colouring9'],Q)
P0=nx.Graph();P0.add_nodes_from(range(n));P0.add_edges_from(E0)
deck=load(D.parent/'2026-12-06-constructive-kempe-repairs'/'kempe-origins.json')
assert len(deck)==180 and len({norm(x['live'])for x in deck})==180
for x in deck:
 y=x['index'];c=list(map(int,b['live_blocker_certificates'][y]['colouring']));proper(c,E0)
 pair=set(x['pair']);mask=set(x['component'])
 assert len(pair)==2 and mask and sorted(x['parent_to_public'])==list(range(9))
 G=P0.subgraph([u for u in range(n)if c[u]in pair]);assert mask in [set(K)for K in nx.connected_components(G)]
 for u in mask:c[u]=next(q for q in pair if q!=c[u])
 proper(c,E0)
 w=list(map(int,x['live']));proper(w,E1)
 assert all(w[u]==x['parent_to_public'][c[u]]for u in range(n)if u not in U)
old={norm(t['colouring'])for t in b['live_blocker_certificates']}
verified_live=set();verified_retained=set();new=set();signs=set()
for x in z['frontier_blocked']:
 c=list(map(int,deck[x]['live']));signs.add(list_proof(E,B,c))
 verified_live.add(norm(c))
for w in z['newly_blocked_original_palettes']:
 c=list(map(int,w));proper(c,E1);list_proof(E,B,c);new.add(norm(c))
for w in z['prior_blocks_retained']:
 c=list(map(int,w));proper(c,E0);list_proof(E,B,c);verified_retained.add(norm(c))
assert verified_live<=new and verified_retained<=old and not verified_retained&new
assert len(verified_live)==len(z['frontier_blocked']) and len(verified_retained)==len(z['prior_blocks_retained'])
assert len(new)==len(z['newly_blocked_original_palettes'])
assert min(len(verified_live),len(verified_retained))>0
active=0
for q in b['inherited_deletion_certificates']:
 T=q['bank'];S=set(T)
 c=list(map(int,q['blocked'][0]['colouring']))
 if not all(c[u]!=c[v]for u,v in E if not set((u,v))&S):continue
 list_proof(E,T,c);active+=1
assert active==z['older_independent_banks']
assert [len(E),len(verified_live),len(signs),len(verified_retained),len(new)]==z['totals']
print('Verified edges, Kempe repairs blocked, distinct Kempe list interfaces, previously blocked palettes retained, and all newly blocked:',z['totals'],'older independent banks',active)
