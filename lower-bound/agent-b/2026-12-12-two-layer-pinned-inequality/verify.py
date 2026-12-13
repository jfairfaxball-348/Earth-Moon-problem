"""A split-cover rank-nine inequality separated by three actual pins on each layer."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import edge,verify_pages
A={0,1,2};H=set(range(5,8));R=list(range(8,13));C={edge(a,b)for a,b in zip(R,R[1:]+R[:1])};V=set(range(13))
def K(U):return set(combinations(sorted(U),2))
def join(U,V):return {edge(a,b)for a,b in product(U,V)}
body=K(A|H)|join(A|H,R)|C
def proper(w,F):
 assert len(w)==13 and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in F)
def reaches(n,Q,S):
 Z={n}
 while True:
  G=Z|{u for u in S-Z if any(edge(u,v)in Q for v in Z)}
  if G==Z:return Z
  Z=G
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
assert {d['deletions']for d in D}=={1,2,3}
for d in D:
 P=verify_pages(d);F=P[0]|P[1]
 assert d['n']==13 and len(F)==64-d['deletions'] and F&K(V-{3,4})==body and (3,4)not in F
 for u in V-{3,4}:
  assert any(edge(u,p)in F for p in [3,4])
  if u not in A:assert sum(edge(u,p)in F for p in [3,4])==1
 # Both sheets separate p and q on deletion of the same three actual
 # anchor sites. Each endpoint remains active in both full sheets.
 for h,Q in enumerate(P):
  Y=set(d['cuts'][h]);assert 4 in Y and 3 not in Y and Y<=V-A
  assert all(len(set(e)&Y)!=1 for e in Q if not(set(e)&A))
  assert 4 not in reaches(3,Q,V-A)
  assert all(any(p in e for e in Q)for p in [3,4])
 # The old body is K6 joined to C5. Because the ports jointly cover
 # every old site, they cannot share a hue in a nine-word.
 proper(d['word9'],F);assert d['word9'][3]!=d['word9'][4]
 held=tuple(d['held']);assert held in C
 proper(d['before'],F-{held});assert d['before'][3]==d['before'][4] and d['before'][held[0]]==d['before'][held[1]]
 print(f'13/{len(F)}: exact nine, both pinned separations and real held-edge words')
