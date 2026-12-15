"""Replay proof search at five reassignments for three pinned 24-site rungs."""
from pathlib import Path
from itertools import combinations
import json,sys,gzip,base64
root=Path(__file__).resolve().parent
def read(f):return json.loads(Path(f).read_text())
def plain(E,n,R):
 assert len(R)==n and sum(map(len,R))==2*len(E)
 D={(u,v)for u,r in enumerate(R)for v in r}
 assert D=={p for u,v in E for p in [(u,v),(v,u)]}
 todo=set(range(n))
 while todo:
  L=[min(todo)];todo.remove(L[0])
  for u in L:
   for v in R[u]:
    if v in todo:todo.remove(v);L.append(v)
  Z={(u,v)for u in L for v in R[u]};m=len(Z)//2;f=not Z
  while Z:
   a,b=t=min(Z);f+=1
   while (a,b) in Z:
    Z.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
   assert (a,b)==t
  assert len(L)-m+f==2
def kur(K):
 G={}
 for a,b in K:G.setdefault(a,set()).add(b);G.setdefault(b,set()).add(a)
 while (v:=next((a for a in G if len(G[a])==2),None)) is not None:
  a,b=G.pop(v)
  if b in G[a]:return False
  G[a].remove(v);G[b].remove(v);G[a].add(b);G[b].add(a)
 S=set(G)
 if len(S)==5:return all(G[a]==S-{a}for a in S)
 if len(S)!=6:return False
 P=G[min(S)]
 return len(P)==3 and all(G[a]==(S-P if a in P else P)for a in S)
def main():
 d=read(sys.argv[1]);n=d['n'];E=sorted(map(tuple,d['edges']))
 assert n==24 and len(E)==126 and d['anchors']==[0,7,3]
 I={e:i for i,e in enumerate(E)}
 pack=read(root/'radius5-cuts.json')
 for s in read(root/'separation-123.json'):
  q=[set(map(tuple,P))for P in s['pages']];A=s['cut'][1]
  assert s['cut'][0]==0
  assert len(q)==len(s['rot'])==2 and not q[0]&q[1] and q[0]|q[1]<=set(E) and len(q[0]|q[1])==123
  for p,r in zip(q,s['rot']):plain(p,n,r)
  S={u for u in range(n)if A>>u&1}
  assert len(S&{6,14,21})==1 and 7 not in S
  P={e for e in E if len(set(e)&S)==1 and 7 not in e};assert P<=q[1]
  assert set(map(tuple,s['pins']))==P
  absent=[I[e]for e in E if e not in q[0]|q[1]];assert len(absent)==3
  assert sorted(map(tuple,s['missing']))==[E[i]for i in absent]
  pins=sum(1<<I[e]for e in P)
  noise=sum(1<<i for i in absent)
  start=sum(1<<I[e]for e in q[1])
  K=[]
  for row in gzip.decompress(base64.b64decode(pack[str(A)])).decode().splitlines():
   l,*L=map(int,row.split());assert l==len(L)==len(set(L)) and all(0<=j<len(E)for j in L)
   assert l>3*n-6 or kur([E[j]for j in L])
   K.append(sum(1<<j for j in L))
  visited=set()
  def dfs(p,flips,left):
   if p in visited:return
   visited.add(p);chosen=None;size=127
   blocked=pins|noise|flips
   for H in K:
    hit=p&H
    if hit and hit!=H:continue
    S=H&~blocked;k=S.bit_count()
    if k<size:
     chosen=S;size=k
     if not size:break
   assert chosen is not None, ('certificate incomplete',A,p)
   if not left:return
   while chosen:
    b=chosen&-chosen;chosen^=b;dfs(p^b,flips|b,left-1)
  for j in range(8):
   p=start|sum(1<<v for i,v in enumerate(absent)if j>>i&1)
   dfs(p,0,5)
  print(A,'radius 5 closed by',len(K),'checked cuts;',len(visited),'partial decisions replayed')
if __name__=='__main__':main()
