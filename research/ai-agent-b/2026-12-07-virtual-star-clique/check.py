"""Verify a virtual-star replacement target and its literal physical lift."""
import itertools,json,gzip,runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
d=runpy.run_path(str(p.parent/'2026-12-06-shared-donor-virtual-triangle'/'check.py'))
def e(u,v):return tuple(sorted((u,v)))
data=json.loads(gzip.decompress((p/'controls.json.gz').read_bytes()))
for z in data:
 t=z['target'];v=t['source_triangle'];assert v==d['v']
 A=v['center'],*v['leaves'];P=[set(map(tuple,W))for W in t['host_pages']];E=P[0]|P[1]
 d['d']['L']['plane'](10,P)
 Q={e(u,v)for u,a,b in t['stars']for v in (a,b)}
 assert E==set(itertools.combinations(range(10),2))-Q
 U=set(range(10));T=d['d']['pages'](v)
 for H,raw in zip(t['stars'],t['mappings'],strict=True):
  M={int(a):b for a,b in raw['map'].items()}
  assert len(M)==v['n'] and len(set(M.values()))==len(M)
  assert tuple(M[u]for u in A)==tuple(H) and set(M.values())&U==set(H)
  U|=set(M.values());E|={e(M[a],M[b])for W in T for a,b in W}
 assert U==set(range(t['n']))and E==set(map(tuple,t['edges']))
 c=t['colouring10'];assert len(c)==t['n'] and set(c)==set(range(10))and all(c[u]!=c[v]for u,v in E)
 # Both missing spokes of each star are virtual differences, so the
 # ten host labels need ten colours even though the edges are missing.
 H=nx.Graph();H.add_nodes_from(range(t['n']));H.add_edges_from(E);assert max(map(len,nx.find_cliques(H)))<=8
 n=z['n'];R=d['d']['pages'](z);d['d']['planar'](z);m=z['quotient_map']
 assert len(m)==n and set(m)==U and {e(m[u],m[v])for u,v in R[0]|R[1]}==E
 d['d']['L']['colour_ok'](n,R,z['colouring9'])
 pairs=list(map(tuple,z['split_ports']))
 assert len(pairs)==n-t['n'] and all(m[u]==m[v]for u,v in pairs)
 F={}
 for b,c in z['literal_split_profiles']:
  d['d']['L']['colour_ok'](n,R,c);assert tuple(b)==tuple(int(c[u]==c[v])for u,v in pairs);F[tuple(b)]=c
 assert set(F)==set(itertools.product((0,1),repeat=len(pairs)))-{(1,)*len(pairs)}
 print('Exact-ten virtual-star target:',t['n'],len(E),'and physical nine-colourable lift',n,len(R[0]|R[1]))
