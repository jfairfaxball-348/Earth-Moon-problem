"""Verify the native input and replay the two exact logical no-extension proofs."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations
from base64 import b85decode
from gzip import decompress
import sys,subprocess,networkx as nx
from pysat.card import CardEnc
from rotcheck import planar_rotation
from formula import coverage,words,d,n,new,E,K,P
def independent():
 C={(u,v):j+1 for j,(u,v)in enumerate((u,v)for u in range(19)for v in new)};z=len(C);Pairs=set()
 for w in words():
  X=tuple(tuple(i for i,v in enumerate(w)if v==j)for j in range(9))
  Pairs.update((A,B)for A in X for B in X)
 L=[sorted({C[u,19]for u in A}|{C[u,20]for u in B})for A,B in sorted(Pairs)]
 def cap(A,k):
  nonlocal z
  X=CardEnc.atmost(A,k,top_id=z,encoding=1);z=max(X.nv,z);L.extend(X.clauses)
 cap(list(C.values()),18)
 for v in new:cap([-C[u,v]for u in range(19)],10)
 for A in nx.find_cliques(nx.Graph(E)):
  for H in combinations(sorted(A),8):L.extend([-C[u,v]for u in H]for v in new)
 assert len(Pairs)==6832
 return z,L
def prove(mode,z,L,checker):
 with TemporaryDirectory()as d:
  w=Path(d);p=w/'input.cnf';q=w/'proof.drat'
  p.write_text(f'p cnf {z} {len(L)}\n'+''.join(' '.join(map(str,v))+' 0\n'for v in L))
  q.write_bytes(decompress(b85decode(''.join((P/f'{mode}.b85').read_text().split()))))
  ran=subprocess.run([checker,str(p),str(q)],capture_output=True,check=True,text=True)
  assert 's VERIFIED'in ran.stdout,ran.stdout
  print(mode,'VERIFIED',z,len(L))
if __name__=='__main__':
 p=[set(map(tuple,t))for t in d['pages']];assert n==21 and p[0]|p[1]==E and not(p[0]&p[1])and len(E)==96
 for r,q in zip(p,d['rot']):planar_rotation(19,r,q)
 L0=list(words());assert len(L0)==60480
 singleton=set()
 for w in L0:
  assert all(w[u]!=w[v]for u,v in E)and len({w[u]for u in K})==8
  singleton|={u for u in range(19)if w.count(w[u])==1}
 assert singleton==set(range(11))
 checker=sys.argv[1]
 C,L,z,W=coverage();prove('adjacent',z,L,checker)
 z,L=independent();prove('independent',z,L,checker)
