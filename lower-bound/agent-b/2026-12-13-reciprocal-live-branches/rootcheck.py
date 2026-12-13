"""Check actual root identifications before propagating the three routes."""
import json
from pathlib import Path
from gzip import decompress
from base64 import b85decode
from rotcheck import e,planar_rotation
from hostcheck import replay as hostcheck
from cellcheck import check
P=Path(__file__).resolve().parent
def read(name):
 return json.loads(decompress(b85decode(''.join((P/name).read_text().split()))))
def verify(d):
 D=d['source_graph'];hostcheck(D);m=D['n'];n=d['n'];I=d['root_identification'];A={int(v):w for v,w in d['label_map'].items()}
 assert n==m-1 and set(A)==set(range(m))and set(A.values())==set(range(n))
 u,v=I;assert A[u]==A[v]
 T=set(map(tuple,D['edges']));assert e(u,v)not in T
 P0=[{tuple(f)for f in q}for q in d['pages']];F=set.union(*P0)
 assert not P0[0]&P0[1] and F==set(map(tuple,d['edges']))=={e(A[u],A[v])for u,v in T}
 for p,r in zip(P0,d['rot']):planar_rotation(n,p,r)
 w=d['word9'];assert len(w)==n and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in F)
 # A proper colouring of the quotient would lift to the native
 # exact-nine source; contraction added no assumption to that lower bound.
 C=[{e(A[u],A[v])for u,v in p}for p in D['pages']];C[1]-=C[0]
 print('Verified exact-nine actual root-folded matching centre',n,len(F),'physical owner changes',len(C[0]^P0[0]))
def compound(d):
 root=d['root'];verify(root)
 h=root['source_graph'];X={int(u):v for u,v in h['map'].items()};J={int(u):v for u,v in root['label_map'].items()}
 F=[e(J[X[u]],J[X[v]])for u,v in [h['local']['output'],*h['local']['missing']]]
 assert F==list(map(tuple,d['comparisons']))
 E=set(map(tuple,root['edges']));known=set(range(root['n']))
 seen=set();n=d['n']
 for p in d['mounts']:
  c=p['cell'];check(c);M={int(u):v for u,v in p['mapping'].items()}
  assert E and len(M)==len(set(M.values()))==c['n']
  assert set(M.values())&known=={M[j]for j in c['ports']}
  assert e(*[M[u]for u in c['input']])==F[p['branch']]and p['branch']not in seen
  seen.add(p['branch'])
  G={e(M[u],M[v])for u,v in c['edges']}
  assert len(E&G)==5
  E|=G;known|=set(M.values())
 assert seen=={0,1,2}and n==56 and len(E)==291
 Q=[{tuple(f)for f in p}for p in d['pages']];assert set.union(*Q)==E==set(map(tuple,d['edges']))and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
 w=d['word9'];assert len(w)==n and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in E)
 # The original fallback cell's entry is literally one vertex in this
 # graph. Its conditional local proof is now unconditional, so one of
 # the three actual child inlets must match in every nine-word.
 print('Verified actual 56/291 three-branch graph, with an unconditionally active fallback inlet')
if __name__=='__main__':
 for d in read('charts.b85'):verify(d)
 compound(read('compound.b85'))
