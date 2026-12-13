"""Verify full old-body overlaps and the exact selected-arc projection of the real triangle."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
from base64 import b85decode
from gzip import decompress
import json,sys
P=Path(__file__).resolve().parent
Q=P.parent/'native-proxy-colour-languages'
if not Q.exists():Q=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(Q))
import verify as prior
from rotation import edge,edges
from controls import geom,word
def load(s):return json.loads(decompress(b85decode(''.join((P/s).read_text().split()))))
def overlap(d,E):
 a,b=d['left'],d['right'];G=prior.local(a,E);H=prior.local(b,E)
 S=edges(d['deleted_left'],31);T=edges(d['deleted_right'],31)
 p,z=d['shared_roles'];assert (p,z)==(29,30)
 assert S<=G-E and T<=H-E and (p,z) not in S|T
 I,J=d['actual_old_overlap'];M=dict(d['second_map']);U=set(range(31));V=set(range(d['n']))
 assert len(M)==len(set(M.values()))==31 and set(M)==U and U|set(M.values())==V
 assert len(I)==len(J) and I and len(set(I))==len(set(J))==len(I) and max(I+J)<29 and min(I+J)>=0
 assert M[p]==p and M[z]==z and list(map(M.__getitem__,J))==I
 assert U&set(M.values())==set(I)|{p,z}
 F=geom(d);assert F==(G-S)|{edge(M[u],M[v])for u,v in H-T}
 assert E<=F and {edge(M[u],M[v])for u,v in E}<=F
 word(d,F,9)
 print('Actual overlap preserving two old rank-nine donors',d['n'],len(F),I,J)
def triple(g,d,E):
 prior.triple(g,E)
 src=g['source'];S=src['sources']+[g['third_source']]
 J=[dict(enumerate(range(31))),dict(src['second_map']),dict(g['third_map'])]
 I=[{v:u for u,v in M.items() if u<29}for M in J]
 X=[]
 assert not src.get('real_additions')
 for a,b in src['extra']+g['extra_cross']:
  (i,u),=[(j,L[a])for j,L in enumerate(I)if a in L]
  (k,v),=[(j,L[b])for j,L in enumerate(I)if b in L]
  assert i!=k
  X.append([i,u,k,v])
 assert X==d['cross'] and len(X)<7
 A=[];B=[];ports=[]
 for j,s in enumerate(S):
  N=prior.local(s,E);p,z=s['proxy'],s['apex']
  U=sorted({u for i,u,k,v in X if i==j}|{v for i,u,k,v in X if k==j});ports.append(U)
  F=d['arcs'][j];M=d['patterns'][j];Y=d['refs'][j];W=d['words'][j]
  assert len(F)==len(M)==len(Y)==len(set(map(tuple,F)))
  assert {tuple(f)for f in F}=={(a,b)for a,b in E|{(v,u)for u,v in E}if edge(a,z)not in N and edge(b,p)not in N}
  D=[];C=[]
  for (a,b),P0,r in zip(F,M,Y):
   assert P0 and len(P0)==len(r)
   for s0,h in zip(P0,r):
    assert 0<=h<len(W)
    w=W[h];assert w[a]==w[z]==0 and w[b]==w[p]==1
    word({'word9':w,'n':31},N,9)
    assert s0==[min(w[i],2)for i in U]
   D.append(tuple(tuple(s0)for s0 in P0))
   C.append(tuple(0 if x==a else 1 if x==b else 2 for x in U))
  A.append(Counter(D));B.append(Counter(C))
 assert ports==d['ports']
 H=[(i,ports[i].index(u),k,ports[k].index(v))for i,u,k,v in X]
 def compat(pattern):
  return all(pattern[i][u]==2 or pattern[i][u]!=pattern[k][v]for i,u,k,v in H)
 @lru_cache(None)
 def low(L):return any(compat(q)for q in product(*L))
 high=sum(x*y*z for (a,x),(b,y),(c,z)in product(*[list(c0.items())for c0 in B])if compat((a,b,c)))
 lower=sum(x*y*z for (a,x),(b,y),(c,z)in product(*[list(c0.items())for c0 in A])if low((a,b,c)))
 assert high==lower==d['upper']==d['lower']==1855536
 # With fewer than seven literal cross edges, after choosing three local words
 # with no same-pinned-hue conflict, independent uniform free-hue permutations
 # make any remaining equality have probability at most 1/7. The union bound
 # guarantees a simultaneous proper composition for all selected alternatives.
 print('Exact selected blocking-arc triples on the native 89-site collar',lower)
def reserve(d,E):
 d0=d['source'];overlap(d0,E)
 M=dict(d0['second_map']);F=geom(d);assert d['n']==d0['n']==58
 assert E<=F and {edge(M[u],M[v])for u,v in E}<=F
 u,v=d['reserved'];assert edge(u,v)in F
 w=d['word9without'];assert w[u]==w[v]
 word({'word9':w,'n':58},F-{edge(u,v)},9);word(d,F,9)
 print('Actual old-label seam with a reserved closing edge',d['n'],len(F),[u,v])
if __name__=='__main__':
 E=prior.donor()
 for g in load('overlaps.b85'):overlap(g,E)
 g,=prior.load('triple.b85')
 triple(g,load('triple-language.b85'),E)
 reserve(load('reserved.b85'),E)
