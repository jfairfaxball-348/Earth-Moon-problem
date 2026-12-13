"""Replay literal paired sectors and a non-universal recolouring-proxy interface."""
from pathlib import Path
from itertools import combinations
from gzip import decompress
from base64 import b85decode
import json
from controls import geom,word
from rotation import edge,edges
from annular import replay
P=Path(__file__).resolve().parent
def compact(E):
 K=set(combinations(range(11),2));F=K-E
 V={u for e in F for u in e}
 assert E<=K and len(F)==len(V)==5 and all(sum(v in e for e in F)==2 for v in V)
def donor():
 d=json.loads((P/'donor.json').read_text())
 E=edges(d['base_pages'][0],11)|edges(d['base_pages'][1],11);compact(E);seen=set(range(11))
 for t in d['steps']:
  n=t['local_order']
  F=set.union(*(edges(p,n)for p in t['local_pages']))
  a,b=t['local_gap'];g=edge(a,b);e=tuple(t['old_edge'])
  assert e in E and g not in F
  if n==9:assert F|{g}==set(combinations(range(9),2))
  else:assert n==11;compact(F|{g})
  M=dict(t['new_map']);assert set(M)==set(range(n)) and len(set(M.values()))==n
  u,=set(M.values())&seen
  assert u in e and u in (M[a],M[b])
  x,=set(e)-{u};y,={M[a],M[b]}-{u}
  assert edge(x,y)==tuple(t['bridge'])
  E=(E-{e})|{edge(M[a],M[b])for a,b in F}|{edge(x,y)}
  seen.update(M.values())
 assert len(seen)==29 and len(E)==134
 assert E==edges(d['edges_part1'],29)|edges(d['edges_part2'],29)
 w=d['colouring9'];assert len(w)==29 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
 return E
def proxy(d,E):
 old=d['source'];n=old['n'];p,z=d['proxy'],d['apex']
 assert n==29 and (p,z)==(n,n+1)and d['n']==n+2
 assert geom(old)==E
 X=geom(d);S=set(d['proxy_sites'])
 assert S and all(0<=v<n for v in S)and all(not(set(e)<=S)for e in E)
 V={a if b in S else b for a,b in E if a in S or b in S}
 assert V==set(d.get('proxy_neighbours',V))
 C=set(d['old_apex_neighbours'])
 assert C<set(range(n))
 assert X==E|{edge(v,p)for v in V}|{edge(v,z)for v in C}|{edge(p,z)}
 word(d,X,9)
 # A 9-colouring without an unproxied old vertex in z's colour would
 # recolour the old z-class by p's different colour and 8-colour the donor.
 print('Native full recolouring proxy with nonuniversal apex',d['n'],len(X),'old aperture',len(C))
def seam(d,E):
 a,b=d['sources'];proxy(a,E);proxy(b,E)
 n=d['n'];z=a['apex'];M=dict(d['second_map'])
 if 'shared_edge'in d:
  shared=set(d['shared_edge']);assert shared=={a['proxy'],a['apex']} and M[b['proxy']]==a['proxy']
  extra=d['extra']
 else:
  shared={d['shared_apex']};assert shared=={z}
  extra=d['cross']
 assert n==a['n']+b['n']-len(shared)
 assert set(M)==set(range(b['n'])) and len(set(M.values()))==b['n']
 assert set(M.values())&set(range(a['n']))==shared
 assert a['apex']==z==M[b['apex']]
 B=edges(a['edges'],a['n'])|{edge(M[u],M[v])for u,v in edges(b['edges'],b['n'])}
 X=edges(extra,n);assert X and not B&X
 assert all(u<a['source']['n'] and v in {M[z]for z in range(b['source']['n'])}for u,v in X)
 H=geom(d);assert H==B|X
 word(d,H,9)
 print('Two genuine proxy donors sharing actual labels',len(shared),n,len(H),len(X))
def get(n):
 return json.loads(decompress(b85decode(''.join((P/n).read_text().split()))))
if __name__=='__main__':
 for d in get('charts.b85'):replay(d)
 E=donor()
 for d in get('proxy.b85'):proxy(d,E)
 if (P/'seam.b85').exists():
  for d in get('seam.b85'):seam(d,E)
 if (P/'coupled.b85').exists():
  for d in get('coupled.b85'):seam(d,E)
