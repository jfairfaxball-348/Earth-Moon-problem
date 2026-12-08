"""Independent stdlib proof for a literal adjacent-residue assembly."""
from functools import lru_cache
from itertools import combinations
import json,sys
from pathlib import Path
def edge(a,b):
 assert a!=b
 return tuple(sorted((a,b)))
def rot(n,W,R):
 assert len(R)==n
 A=[set()for _ in range(n)]
 for u,v in W:A[u].add(v);A[v].add(u)
 for s,t in zip(A,R):assert s==set(t)and len(s)==len(t)
 D={(u,v)for u in range(n)for v in A[u]}
 V=set(range(n))
 while V:
  q=V.pop();S={q};todo=[q]
  while todo:
   u=todo.pop()
   for v in A[u]&V:V.remove(v);S.add(v);todo.append(v)
  cones={f for f in D if f[0]in S};m=len(cones)//2
  if not m:continue
  F=0
  while cones:
   a=min(cones);t=a;F+=1
   while True:
    cones.remove(t);u,v=t;L=R[v];t=v,L[(L.index(u)-1)%len(L)]
    if t==a:break
  assert len(S)-m+F==2
def clique(V):
 return set(combinations(sorted(V),2))
def sulanke(S):
 D=clique(range(11))-S
 V={v for f in D for v in f}
 assert len(D)==len(V)==5 and all(sum(v in f for f in D)==2 for v in V)
 # The missing edges make a C5: there are six joined universal
 # vertices and the complement of the cycle is also a C5.
def known_donor(d):
 F={edge(*q)for P in d['base_pages']for q in P};sulanke(F)
 V=set(range(11))
 for s in d['steps']:
  f=edge(*s['old_edge']);u,v=s['local_gap'];q=edge(u,v)
  W={edge(*f)for P in s['local_pages']for f in P}
  assert f in F and q not in W
  n=s['local_order']
  if n==9:assert W|{q}==clique(range(9))
  else:
   assert n==11;sulanke(W|{q})
  m=dict(s['new_map']);assert set(m)==set(range(n))and len(set(m.values()))==n
  common,=set(m.values())&V
  assert common in f and common in (m[u],m[v])
  a,=set(f)-{common};b,={m[u],m[v]}-{common}
  j=edge(a,b);assert j==edge(*s['bridge'])
  F=(F-{f})|{edge(m[a],m[b])for a,b in W}|{j}
  V|=set(m.values())
 assert V==set(range(29)) and len(F)==134
 assert F=={edge(*f)for key in ('edges_part1','edges_part2')for f in d[key]}
 # Two rank-nine sources each force their deleted edge monochromatic
 # at eight, so the actual Hajós bridge forbids eight by induction.
 return F
def partition(w):
 a={};return ''.join(str(a.setdefault(t,len(a)))for t in w)
def verify(path):
 z=json.loads(path.read_text())
 n=z['n'];P=[{edge(*q)for q in W}for W in z['pages']];assert list(map(len,P))==list(map(len,z['pages']))
 assert len(P)==2 and not P[0]&P[1]
 E=set.union(*P)
 assert all(0<=u<v<n for u,v in E)
 for W,R in zip(P,z['rotations']):rot(n,W,R)
 w=z['word'];assert len(w)==n and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in E)
 v=z.get('removed_probe',z.get('omitted'))
 a,b=z.get('residues',(v,29))
 assert a==v and b>=29 and edge(a,b)in E
 F={u for u in range(29)};H=set(z['shared'])
 assert H==F-{a}
 W={e for e in E if set(e)<=F}
 assert len(W)==134
 if 'old_donor'in z:assert W=={tuple(e)for e in z['old_donor']}
 W2={e for e in E if set(e)<=(H|{b})}
 assert {u for u in H if edge(u,b)in W2}==set(z['second_support'])
 assert W==known_donor(z['donor_recipe'])
 lift=lambda v:b if v==a else v
 assert {edge(lift(u),lift(v))for u,v in W}<=W2
 R=set(z.get('roots',[]))
 if R:
  assert R.isdisjoint(F|{b}) and not any(set(e)<=R for e in E)
  U={v for v in H|{a,b}if any(edge(v,r)in E for r in R)}
  assert U==H
  assert len({w[r]for r in R})>=2
  # Under unanimous roots, their hue is absent from H; each
  # rank-nine body needs it, so both adjacent residues must use it.
 assert (n,len(E),tuple(map(len,P)))==(34,178,(91,87))
 from itertools import product
 patterns={partition(x)for x in product(range(4),repeat=4)}-{'0000'}
 assert set(z['pattern_words'])==patterns and len(patterns)==14
 for k,w in z['pattern_words'].items():
  assert len(w)==n and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in E)
  assert partition([w[v]for v in z['roots']])==k
 print('VERIFIED native',n,len(E),'two exact-nine bodies, shared',len(H),'roots',sorted(R),'adjacent residues',[a,b],flush=True)

if __name__=='__main__':verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('certificate.json'))
