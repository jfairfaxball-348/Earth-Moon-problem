"""Dependency-free certificate for a compact, genuinely identified fallback tree."""
import json
from pathlib import Path
from gzip import decompress
from base64 import b85decode
from itertools import product,combinations
from rotcheck import e,planar_rotation
from cellcheck import check
def pages(d):
 n=d['n'];Q=[set(map(tuple,p))for p in d['pages']]
 assert not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
 if 'edges' in d:assert set.union(*Q)==set(map(tuple,d['edges']))
 return Q
def words(n,E,w0,order,k):
 w=dict(w0)
 nbr=[{v if u==j else u for u,v in E if j in (u,v)}for j in range(n)]
 assert all(w[u]!=w[v] for u,v in E if u in w and v in w)
 def descend(i,h):
  if i==len(order):yield tuple(w[j]for j in range(n));return
  u=order[i];avoid={w[v]for v in nbr[u]if v in w}
  for c in range(min(h+1,k)):
   if c in avoid:continue
   w[u]=c;yield from descend(i+1,max(h,c+1));del w[u]
 yield from descend(0,len(set(w.values())))
def patt(w,F):return tuple(int(w[u]==w[v])for u,v in F)
def replay(d):
 Q=pages(d);F=d['fold'];J={int(u):v for u,v in F['map'].items()};x,y=d['inlet']
 assert len(J)==32 and F['n']==31 and len(set(J.values()))==31 and J[x]==J[y]
 assert all(any(all(a not in z for z in p)for a in (x,y))for p in Q)
 P=pages(F)
 assert P==[{e(J[u],J[v])for u,v in p}for p in Q]and sum(map(len,P))==159
 w=F['word9'];assert len(w)==31 and len(set(w))==9 and all(w[u]!=w[v]for u,v in set.union(*P))
 R=d['root'];E=set.union(*pages(R));fl=list(map(tuple,R['flags']));n=R['n']
 assert len(E)==42 and n==11 and R['inlet']==[x,y]
 G={e(y if u==x else u,y if v==x else v)for u,v in E}
 assert G==set(combinations(sorted(set(range(n))-{x}),2))-set(fl)
 root=list(words(n,E,{x:0,y:0},sorted(set(range(n))-{x,y}),9))
 assert root
 assert all(any(patt(w,fl))for w in root)
 known=set(range(n));own=[set(p)for p in pages(R)];used=set();children=[]
 for d0 in d['grammar']:
  C=d0['local'];check(C);M={int(u):v for u,v in d0['map'].items()};pins=set(C['ports'])
  f=e(*[M[u]for u in C['input']]);assert f in fl and f not in used;used.add(f)
  assert len(M)==11 and len(set(M.values()))==11 and set(M.values())&known=={M[u]for u in pins}
  T=set(map(tuple,C['edges']));known.update(M.values())
  assert {e(M[u],M[v])for u,v in T if {u,v}<=pins}<=set.union(*own)
  for i in range(2):
   own[i]|={e(M[u],M[v])for u,v in C['pages'][i^d0['phase']]if not {u,v}<=pins}
  children.append((C,M,pins,T))
 assert len(used)==3 and own==Q
 assert known==set(range(32))
 eight=list(words(n,E,{x:0,y:0},sorted(set(range(n))-{x,y}),8))
 def childword(C,M,pins,T,rw,k):
  D={};W={}
  for u in sorted(pins):D.setdefault(rw[M[u]],len(D));W[u]=D[rw[M[u]]]
  return words(11,T,W,sorted(set(range(11))-pins),k),tuple(sorted(W.items()))
 assert any(all(next(childword(*a,rw,8)[0],None)for a in children)for rw in eight)
 assert not next(words(n,E,{x:0,y:0},sorted(set(range(n))-{x,y}),7),None)
 result=set();cache={}
 for rw in root:
  get=[]
  for C,M,pins,T in children:
   options,W=childword(C,M,pins,T,rw,9)
   H=[C['output'],*C['missing']]
   key=(tuple(sorted(T)),W,tuple(map(tuple,H)))
   if key not in cache:cache[key]={patt(v,H)for v in options}
   get.append(cache[key])
  result.update((patt(rw,fl),*flags)for flags in product(*get))
 assert len(root)==4 and len(result)==690 and {patt(w,fl)for w in root}=={(0,0,1),(0,1,0),(1,0,0),(1,1,0)}
 print('Root colourings, root patterns and full profiles:',len(root),sorted({patt(w,fl)for w in root}),len(result))
 print('31 vertices, 159 edges, two rotation systems, exactly eight colours.')
if __name__=='__main__':
 d=json.loads(decompress(b85decode(''.join(Path(__file__).with_name('tree.b85').read_text().split()))))
 replay(d)
