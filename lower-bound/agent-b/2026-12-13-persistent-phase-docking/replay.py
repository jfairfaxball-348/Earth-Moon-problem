"""Exact persistent-cut replay, without relying on the discovery solver."""
import base64,gzip,json
from pathlib import Path
from itertools import combinations,product
from rotcheck import e,planar_rotation
P=Path(__file__).parent
def bip(d):
 Q=[set(map(tuple,p))for p in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(d['n'],p,r)
 return Q
def proper(n,F,w):
 assert len(w)==n and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in F)
def mask(w,L):return sum((w[u]==w[v])<<i for i,(u,v)in enumerate(L))
def quiet(n,E,p):
 D=[set()for j in range(n)]
 for u,v in E:D[u].add(v);D[v].add(u)
 a,b=p;W=[a];S={a}
 for u in W:
  for v in D[u]-S:S.add(v);W.append(v)
 return b not in S
def qtable(z,Q):
 n=z['n'];return [[quiet(n,p,g)for p in Q]for g in z['flags']]
def local(d):
 Q=bip(d);F=set.union(*Q);L=list(map(tuple,d['flags']));B=d['projection']
 assert d['n']==13 and len(F)==45 and set(B)==set(range(10))
 assert {tuple(g)for g in combinations(range(13),2)if B[g[0]]==B[g[1]]}==set(L)
 assert {e(B[u],B[v])for u,v in F}==set(combinations(range(10),2))
 assert [[quiet(13,p,g)for p in Q]for g in L]==[[True,True],[False,True],[True,False]]
 assert [[quiet(13,p|{L[0]},g)for p in Q]for g in L[1:]]==[[False,True],[True,False]]
 assert set(d['words'])==set(map(str,range(7)))
 for k,w in d['words'].items():proper(13,F,w);assert mask(w,L)==int(k)
 return Q
def main():
 d=json.loads(gzip.decompress(base64.b64decode((P/'cert.b64').read_bytes())))
 t=d['negative'];B=d['base'];Q=local(t);U=bip(B);F0=set.union(*U)
 n=11;H={f for f in F0 if max(f)<n};V=set(range(n))
 A={u for u in V if all(u==v or e(u,v)in H for v in V)};S=V-A
 assert B['n']==12 and len(A)==6 and len(S)==5 and len(H)==50
 assert all(sum(u in f for f in H if set(f)<=S)==2 for u in S)
 h,k=B['refs'];a=[e(h,11),e(k,11)]
 assert e(h,k)in H and F0==H|{(u,11)for u in V-{h,k}}
 P0=B['modes'];assert {u for u,w in P0}=={h,k}
 for u,w in P0:proper(12,F0,w);assert mask(w,a)==(1<<[h,k].index(u))
 f=d['folded'];F=bip(f);M=f['fold'];L=list(map(tuple,t['flags']))
 assert len(M)==13 and len(set(M))==12 and M[0]==M[1]
 assert F==[{e(M[u],M[v])for u,v in p}for p in Q]
 assert qtable(f,F)==[[False,True],[True,False]]
 assert set(f['words'])=={'0','1','2'}
 for k,w in f['words'].items():proper(12,set.union(*F),w);assert int(k)==mask(w,f['flags'])
 print('Native persistent two-port NAND',f['n'],len(set.union(*F)))
 r=d['chart'];R=bip(r);FR=set.union(*R);B1=[p.copy()for p in U];K=[];Z=set(range(12))
 for i,(p,m)in enumerate(zip(r['phases'],r['maps'])):
  assert set(m)&Z==set(a[i])=={m[0],m[1]} and len(m)==len(set(m))==13
  Z|=set(m);K.extend(e(m[u],m[v])for u,v in L[1:])
  for j,S0 in enumerate(Q):B1[j^p]|={e(m[u],m[v])for u,v in S0}
 assert B1==R and K==list(map(tuple,r['flags'])) and Z==set(range(34))
 assert len(FR)==149 and all(sum(q)==1 for q in qtable(r,R))
 W=r['modes']
 assert set(W)=={f'{i}:{b}'for i,b in product(range(2),range(16))if ((b>>(2*i))&3)!=3}
 for j,w in W.items():
  i,k=map(int,j.split(':'));proper(34,FR,w);assert mask(w,a)==1<<i and mask(w,K)==k
 # NAND at the active base choice excludes its double match, so the
 # four hard comparisons cannot all match. Explicit words cover the rest.
 print('Native persistent four-input NAND with actual dual selector',r['n'],len(FR),len(W),qtable(r,R))
if __name__=='__main__':main()
