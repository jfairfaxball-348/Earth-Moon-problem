"""Minimum lost list-colour incidences needed for an actual Hall obstruction."""
import itertools as I,json,sys,time
from pathlib import Path
from collections import Counter
from replay_compact_independent import words,receiver
from rotation_replay import verify_pages

def hall_damage(L):
 # Hall fails iff a nonempty group set meets <= |X|-1 colours.
 # For fixed X, preserving the most popular |X|-1 colours minimizes damage.
 B=list(map(set,L));q=len(B);V=[[]for _ in range(1<<q)];V[0]=[0]*9;best=10**9;arg=None
 for s in range(1,1<<q):
  i=(s&-s).bit_length()-1;prev=V[s&(s-1)]
  K=[a+int(c in B[i])for c,a in enumerate(prev)];V[s]=K
  R=sorted(range(9),key=lambda c:(-K[c],c))[:s.bit_count()-1]
  h=sum(K)-sum(K[c]for c in R)
  if h<best:best=h;arg=(s,R)
  if best==0:break
 assert (best==0)==(not receiver(B))
 return best,arg

def lists(E,m,n,w):
 return [set(range(9))-{w[a]for a in range(m)if (a,u)in E}for u in range(m,n)]

def merge(L,m,a,b):
 a-=m;b-=m
 return [v for i,v in enumerate(L)if i not in (a,b)]+[L[a]&L[b]]

def inspect(d):
 E=verify_pages(d);n=d['n'];m=d['marker_n'];F={f for f in E if f[1]<m};missing=d['spoke_dropped'];r=d['reserve'];D=[]
 for w in words(m,F):
  L=lists(E,m,n,w)
  x,_=hall_damage(L)
  y,_=hall_damage(merge(L,m,*missing))
  z,_=hall_damage(merge(L,m,*r))
  D.append((w,x,y,z))
 return E,D
def main():
 for p in sorted(Path().glob('native-A-compact-twin-tip-reserve-*.json'))+sorted(Path().glob('native-A-tip-reserve-retarget-*.json')):
  d=json.loads(p.read_text());E,A=inspect(d);slack=6*d['n']-12-len(E)
  print(p,d['n'],len(E),'slack',slack,'damages A/B',Counter((x,y)for w,x,y,z in A),'strongest contact-only',max((max(x,y)for w,x,y,z in A),default=0),flush=True)
  p2=Path(f'A9826/matching-preclusion-{p.stem}.json');p2.write_text(json.dumps(dict(board=p.name,slack=slack,live=A),separators=(',',':'))+'\n')
if __name__=='__main__':main()
