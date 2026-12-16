"""Replay quotient geometry, boundary charts, and hard original comparisons."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse,runpy
ROOT=Path(__file__).resolve().parent

def subdivision(E):
 N={}
 for u,v in E:N.setdefault(u,set()).add(v);N.setdefault(v,set()).add(u)
 while (x:=next((u for u in N if len(N[u])==2),None)) is not None:
  u,v=N.pop(x)
  if v in N[u]:return False
  N[u].remove(x);N[v].remove(x);N[u].add(v);N[v].add(u)
 S=set(N)
 if len(S)==5:return all(N[u]==S-{u}for u in S)
 if len(S)!=6:return False
 A=N[min(S)];B=S-A
 return len(A)==len(B)==3 and all(N[u]==B for u in A) and all(N[v]==A for v in B)

def run(src):
 a=runpy.run_path(str(src/'replay.py'))
 load,E,colour,part,geo,proper=(a[k]for k in ('load','E','colour','part','geometry','proper'))
 original=load(src/'fork-51-280.json');prior=geo(original);old=E(original['edges'])
 raw=load(ROOT/'fold-50-273.json');veto=load(ROOT/'veto-50-274.json')
 Q=geo(raw);Z=geo(veto)
 assert raw['blocks']==veto['blocks']
 assert [u for b in raw['blocks']for u in b]==list(range(51))
 assert [b for b in raw['blocks']if len(b)>1]==[[15,16]]
 m={u:i for i,b in enumerate(raw['blocks'])for u in b}
 def f(e):
  a,b=sorted(m[v]for v in e);assert a!=b
  return a,b
 assert raw['pins']==veto['pins']==[m[v]for v in original['pins']]
 assert Q[0]|Q[1]=={f(e)for e in old}
 assert all(Q[j]<={f(e)for e in prior[j]}for j in range(2))
 assert list(map(len,Q))==[138,135] and list(map(len,Z))==[138,136]
 assert len(Q[0]|Q[1])==273
 assert Z==[Q[0],Q[1]|{f((15,18))}] and f((15,18))not in Q[0]|Q[1]
 pairs=[(1,15),(12,15),(15,18)]
 certs=load(ROOT/'hard-edges.json')
 assert {(tuple(c['edge']),c['page'])for c in certs}=={(e,j)for e in pairs for j in range(2)}
 for c in certs:
  e=tuple(c['edge']);O=E(c['obstruction']);assert e not in old and e in O
  assert O<=prior[c['page']]|{e} and subdivision(O)
 stats=Counter()
 for p in part(7):
  key=''.join(map(str,p));g=dict(zip(original['pins'],p))
  L=colour(51,old,original['pins'],p) is not None
  expected=L and g[1]!=g[15] and g[12]!=g[15]
  a=colour(50,Q[0]|Q[1],raw['pins'],p) is not None
  b=colour(50,Z[0]|Z[1],veto['pins'],p) is not None
  assert a==expected and b==(expected and g[15]!=g[18])
  assert a==(key in raw['words']) and b==(key in veto['words'])
  for X,W,flag in [(Q,raw,a),(Z,veto,b)]:
   if flag:
    w=W['words'][key];proper(w,50,X[0]|X[1]);assert tuple(w[v]for v in W['pins'])==p
  dormant=all(p[i]!=p[j]for i,j in [(0,1),(2,3),(4,5),(4,6)])
  for i,flag in enumerate((L,a,b)):
   if flag:stats[i,0]+=1;stats[i,1]+=dormant
 assert [stats[i,0]for i in range(3)]==[116,61,45]
 assert [stats[i,1]for i in range(3)]==[30,20,13]
 assert '0123456' in veto['words']
 W=load(ROOT/'two-comparison-cover.json');assert len(W)==61
 all_missing=set(combinations(range(50),2))-(Z[0]|Z[1])
 for w in W:
  proper(w,50,Z[0]|Z[1]);assert tuple(w[v]for v in veto['pins'])==tuple(range(7))
 conflicts=[{e for e in all_missing if w[e[0]]==w[e[1]]}for w in W]
 for e in conflicts[0]:
  # If the first word fails, take one added edge e that it violates.
  # Among all the words that avoid e, no second edge is a common conflict.
  assert any(e not in c for c in conflicts)
  assert not set.intersection(*(c for c in conflicts if e not in c))
 print('VERIFIED: 61 literal words preserve seven distinct hues under any two edge additions.')
 T=load(ROOT/'three-comparison-cover.json');assert len(T)==447
 for w in T:
  proper(w,50,Z[0]|Z[1]);assert tuple(w[v]for v in veto['pins'])==tuple(range(7))
 C=[{e for e in all_missing if w[e[0]]==w[e[1]]}for w in T]
 for e in C[0]:
  U=[c for c in C if e not in c];assert U
  for f in U[0]:
   V=[c for c in U if f not in c];assert V and not set.intersection(*V)
 print('VERIFIED: 447 literal words preserve seven distinct hues under any three edge additions.')
 print('VERIFIED: three originally hard comparisons; 116 -> 61 -> 45 partitions; 30 -> 20 -> 13 dormant.')

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('seed_packet',type=Path)
 run(p.parse_args().seed_packet)
