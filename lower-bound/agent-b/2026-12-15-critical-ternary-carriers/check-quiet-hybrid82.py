"""Complete nine-list search with canonical renaming of as-yet-unused free hues."""
import json
from pathlib import Path

def rec_words(E,neighbour,pattern,k=9):
 n=len(neighbour)
 r=1+max(pattern)
 full=(1<<k)-1; palette=(1<<r)-1
 lists=[full&~sum(1<<c for c in {pattern[t]for t in T})for T in neighbour]
 A=[set()for i in range(n)]
 for u,v in E:
  A[u].add(v);A[v].add(u)
 mark=[0]*n;openv=set(range(n));count=0
 def go(used):
  nonlocal count
  count+=1
  if not openv:return True
  unused=full&~used
  allowed=used|(unused&-unused)
  def options(u):
   mask=0
   for v in A[u]:mask|=mark[v]
   return lists[u]&allowed&~mask
  M,u=min(((options(v),v)for v in openv),key=lambda pair:(pair[0].bit_count(),-len(A[pair[1]]),pair[1]))
  openv.remove(u)
  while M:
   bit=M&-M;M^=bit;mark[u]=bit
   if go(used|bit):return True
  mark[u]=0;openv.add(u)
  return False
 return go(palette),count

if __name__=='__main__':
 base=Path(__file__).resolve().parent
 d=json.loads((base/'double-cover82-quiet.json').read_text())
 Z=json.loads((base/'double82-quiet-profiles.json').read_text())
 E=[(u,v)for u,v in d['edges'] if v<17]
 N=[set()for i in range(17)]
 for u,v in d['edges']:
  if v>=17:N[u].add(v-17)
 for s in Z['additional']:
  ok,c=rec_words(E,N,list(map(int,s)));assert not ok
  print('quiet hybrid',s,c,'states',flush=True)
