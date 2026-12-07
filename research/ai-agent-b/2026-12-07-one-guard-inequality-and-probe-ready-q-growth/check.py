"""Replay every literal modified Hajós identity and the three safe shared roles."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import importlib.util
import networkx as nx

def e(a,b):
 assert a!=b
 return tuple(sorted((a,b)))

def C(Y):return {e(a,b)for a,b in it.combinations(Y,2)}

def verified(z,prior):
 spec=importlib.util.spec_from_file_location('ore_seed_archive',prior/'audit.py')
 A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
 root=json.loads(gzip.decompress(base64.b64decode((prior/'literal-no-K8-27-129.json.gz.b64').read_text())))
 P,n=A.network(root);F=set.union(*P)
 assert n==27 and len(F)==129
 if 'root_neutral_repair' in z:
  r=z['root_neutral_repair'];s=root['splice_steps'][0]
  u=s['deleted_bridge'][0];v=s['deleted_bridge'][1];w=next(x for x in s['new_bridge']if x!=v)
  assert (u,v,w)==(r['moved_from'],r['moved_to'],r['bridge_other'])
  J=set(s['anchor_map'])-{u};X=set(r['foreign_vertices']);assert X<=J and X
  rem={e(u,x)for x in X};add={e(v,x)for x in X}
  assert rem< F and not F&add and rem=={tuple(f)for f in r['removed']} and add=={tuple(f)for f in r['added']}
  # The left exact-nine atom minus its old anchor edge forces
  # u=v in any eight-word, so cross-spokes may change owners.
  F=(F-rem)|add
 t=z['seed']['base_first_k9_splice'];J=t['image'];x,y=t['new_deleted_local'];u=J[x];f=tuple(t['removed']);v=next(v for v in f if v!=u)
 assert u in f and f in F and len(J)==9 and set(J)=={u}|set(range(n,n+8))
 assert tuple(t['new_bridge'])==e(v,J[y])
 n+=8;F=(F-{f})|(C(J)-{e(J[x],J[y])})|{e(v,J[y])}
 R=[set(map(tuple,z['seed'][f'edges_part{j}']))for j in(1,2)];A.plane(R,n)
 assert set.union(*R)==F
 A.color(z['seed']['colouring9'],9,n,F)
 for t in z['repaired_Q_splices']:
  u,v=t['hinge'],t['detached'];f=tuple(t['old_edge']);J=t['map']
  assert f in F and f==e(u,v) and len(J)==11 and set(J)=={u}|set(range(n,n+10))
  W=[set(map(tuple,P))for P in t['source_pages']];A.plane(W,11)
  Q=set.union(*W);B=nx.Graph(sorted(Q));K={w for w,d in B.degree if d==10};Y=B.subgraph(set(B)-K)
  assert len(Q)==50 and len(K)==6 and len(Y)==5 and nx.is_connected(Y) and all(d==2 for _,d in Y.degree)
  g=tuple(t['omitted_Q_edge']);S={tuple(x)for x in t['transferred_Q_edges']};x=J.index(u)
  assert x in K and x in g and g not in S and {g}|S<=Q and all(x in f for f in S)
  T={next(u for u in f if u!=x)for f in {g}|S}
  W0={e(v,J[u])for u in T};assert W0=={tuple(f)for f in t['new_cross_edges']}
  # Any eight-word on F-f would make u=v. Restoring that
  # equality on the new Q labels reconstitutes K6+C5.
  U={e(J[u],J[v])for u,v in Q-{g}-S}
  F=(F-{f})|U|W0;n+=10
 E=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];A.plane(E,n)
 assert set.union(*E)==F and z['n']==n and len(F)==164+49*len(z['repaired_Q_splices'])
 A.color(z['colouring9'],9,n,F)
 G=nx.Graph(sorted(F));L=[set(C)for C in nx.find_cliques(G)if len(C)>=8]
 assert all(len(C)==8 for C in L)
 X=set(z['k8free_output_region']);S=set(z['reserve_candidates'])
 assert all(not W&X and S<=W for W in L) and S and not S&X
 assert z['relative_excess']==len(F)-5*n+20
 return F

def inequality(g):
 n=g['n'];u,v,p=g['hinge'],g['detached'],g['probe']
 P=[{tuple(f)for f in g[f'edges_part{j}']}for j in (1,2)]
 E=set.union(*P)
 assert n==13 and len(E)==62 and len(P[0])==32 and len(P[1])==30 and not P[0]&P[1]
 assert all(nx.check_planarity(nx.Graph(R))[0]for R in P)
 assert e(u,v) not in E and {f for f in E if p in f}=={e(p,i)for i in range(n)if i!=p}
 D={f for f in E if p not in f};Q={e(u if a==v else a,u if b==v else b)for a,b in D}
 assert len(Q)==len(D)==50
 G=nx.Graph(sorted(Q));K={a for a,d in G.degree if d==10};H=G.subgraph(set(G)-K)
 assert len(K)==6 and len(H)==5 and nx.is_connected(H) and all(d==2 for a,d in H.degree)
 # The universal guard uses one hue; the other twelve labels
 # use at most eight. If u=v, collapsing them would give an
 # eight-word on the displayed K6+C5, impossible.
 c=g['colouring9'];assert len(c)==13 and set(c)<=set(range(9)) and c[u]!=c[v]
 assert all(c[a]!=c[b]for a,b in E)
 for j in (0,1):
  H=nx.Graph(f for f in P[j]if p not in f);H.add_nodes_from((u,v))
  assert nx.has_path(H,u,v)==(j==0)
 print('13/62 exact-nine one-guard inequality, with a quiet second sheet.')


if __name__=='__main__':
 here=Path(__file__).resolve().parent
 prior=here.parent/'2026-12-07-build-k8-free-ore-cones'
 inequality(json.loads((here/'actual-fully-covered-Q-growth-unit-13-62.json').read_text()))
 for f in sorted(here.glob('actual-probe-ready-chain-*.json')):
  z=json.loads(f.read_text());E=verified(z,prior)
  print(z['n'],len(E),'native exact nine;',len(z['reserve_candidates']),'vertices each hit every K8.')
