"""Portable explicit words for a fixed-receiver extension cutoff."""
from pathlib import Path
import json,gzip,base64
from itertools import combinations
from rotcheck import planar_rotation
P=Path(__file__).parent
D=json.loads(gzip.decompress(base64.b85decode(''.join((P/'cert.b85').read_text().split()))))
def read(d):
 n=d['n'];Q=[set(map(tuple,q))for q in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
 return n,set.union(*Q)
def check_word(w,n,E):
 assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
def pal(w,S):return frozenset(w[i]for i in S)
def signature(n,E):return n,frozenset(E)
A={}
for d in D['A-equal-four-contact-screen']:
 n,E=read(d);assert (n,len(E))==(18,93)
 W=d['words']
 assert W
 for w in W:check_word(w,n,E)
 S=[q for q in combinations(range(n),4)if all(len(pal(w,q))==4 for w in W)]
 assert S==[tuple(q)for q in d['sets']]
 assert len({tuple(pal(w,q)for w in W)for q in S})==len(S)
 A[signature(n,E)]=len(S)
assert sorted(A.values())==[287,303]
for d in D['A-fixed-extensions-singleton-cert']:
 n,E=read(d);m=len(E);check_word(d['word9'],n,E)
 s=6*n-12-m
 for v,w in d['singleton'].items():check_word(w,n,E);assert w.count(0)==1 and w[int(v)]==0
 assert (n,m)in ((18,93),(19,101),(19,102))
 if n==18:
  assert len(d['singleton'])>6+s and s==3 and signature(n,E)in A
  assert all(3*r-r*(r-1)//2>s for r in range(2,6))
  # Six new sites use exactly the budget, are a K6, and each has four
  # old neighbours. By Hall all their allowed lists would have to be
  # the same five hues in every old nine-word. The distinguishing
  # words above force the four-contact mask to coincide for all six.
  # No triangle is allowed in its induced separator (K9 with the new
  # K6); a triangle-free four-set has at most one cycle, but both
  # saturated planar sheets would need a cycle across that separator.
 else:
  assert all(3*r-r*(r-1)//2>s for r in range(1,7))
 print(f'{n}/{m}: no induced-fixed biplanar extension by up to six vertices can require ten.')
