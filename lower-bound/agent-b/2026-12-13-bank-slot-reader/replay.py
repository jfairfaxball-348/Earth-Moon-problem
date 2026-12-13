"""Exact ordinary-nine readout from canonical independent-class partitions."""
from itertools import combinations
from pathlib import Path
import json,sys
P=Path(__file__).resolve().parent
L=P.parent/'native-proxy-colour-languages'
if not L.exists():L=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(L))
from controls import geom,word
def e(u,v):return tuple(sorted((u,v)))
def matching_rows(n,F,singles):
 C=[{v for v in range(n)if v!=u and e(u,v)not in F}for u in range(n)]
 def visit(V,k,A):
  if not V:
   if k==0:yield A
   return
  if k>len(V)or (len(V)-k)%2:return
  v=min(V);U=V-{v}
  if k:yield from visit(U,k-1,A+({v},))
  for u in sorted(C[v]&U):yield from visit(U-{u},k,A+({u,v},))
 return visit(set(range(n)),singles,())
def verify(d):
 F=geom(d);word(d,F,9)
 b=d['outlet'];n=d['n'];assert (n,b)==(17,16)
 O={tuple(x)for x in d['old_edges']};G=set(d['guards']);T=set(d['slots'])
 assert len(T)==2 and tuple(sorted(T))in O and O|{e(b,u)for u in G}==F and not G&T and len(O)==75
 assert all(any(e(u,v)in O for u,v in combinations(U,2))for U in combinations(range(b),3))
 assert next(matching_rows(b,O,0),None)is None
 ct=0
 for row in matching_rows(b,O,2):
  ct+=1
  assert all(S&G for S in row if not S&T)
 assert ct==d['exact_old_partitions']==7200
 assert set(map(int,d['witnesses']))==T
 for k,w in d['witnesses'].items():
  word({'n':n,'word9':w},F,9)
  assert w[b]==w[int(k)]
 print('Exact-nine native sparse reader, both possible outlet hues',n,len(F),sorted(T),len(G),ct)
def target(s,d):
 source={tuple(e)for e in s['edges']};T=d['old_interface'];V=set()
 X=set();A=d['probes'];assert d['n']==43 and T==[2,9,3,5] and len(A)==3
 for row,b in zip(d['maps'],A):
  M=dict(row);U=set(M.values());assert set(M)==set(range(17))and len(U)==17
  assert [M[x]for x in T]==list(range(4))and M[16]==b
  assert U&V==(set() if not V else set(range(4)));V|=U
  X|={e(M[u],M[v])for u,v in source}
 X|=set(combinations(sorted(A),2))
 assert len(X)==243 and V==set(range(43))and X=={tuple(x)for x in d['edges']}
 assert all(e(a,b)in X for a,b in combinations(range(4),2))
 word(d,X,10)
 V=set(range(43));E=set(X)
 while True:
  L={v for v in V if sum(v in f for f in E)<=8}
  if not L:break
  V-=L;E={f for f in E if set(f).isdisjoint(L)}
 assert (len(V),len(E))==(28,168) and len(E)>6*len(V)-12
 print('Exact ten overlap ruled out by hereditary Euler',d['n'],len(X),'core',len(V),len(E))
if __name__=='__main__':
 rows=json.loads((P/'readers.json').read_text())
 for q in rows:verify(q)
 z=P/'target.json'
 if z.exists():target(rows[0],json.loads(z.read_text()))
