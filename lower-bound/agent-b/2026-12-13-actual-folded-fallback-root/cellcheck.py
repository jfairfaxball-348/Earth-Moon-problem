"""Verify real mixed fallback clauses and reversible three-pin star attachments."""
from pathlib import Path
from itertools import combinations
import json
from rotcheck import e,planar_rotation
def check(d):
 n=d['n'];Q=[{tuple(f)for f in p}for p in d['pages']];E=set.union(*Q);A=set(d['ports']);M=set(map(tuple,d['missing']))
 x,y=d['input'];u,v=d['output'];a,b=sorted(A-{x,y});I=set(range(n))-A
 assert n==11 and len(I)==7 and {u,v}<=I and len(E)+len(M)==46
 assert not Q[0]&Q[1] and E==set(map(tuple,d['edges'])) and not M&E and M<={e(u,k)for u in I for k in (a,b)}
 assert {e(i,j)for i,j in combinations(sorted(I),2)}-{e(u,v)}=={f for f in E if set(f)<=I}
 assert all(sum(e(s,i)in E for i in (x,y))==1 for s in I)
 assert {e(s,k)for s in I for k in (a,b)}<=E|M
 assert {e(a,b),e(a,x),e(a,y),e(b,x),e(b,y)}<=E
 # With equal inlet, each body label avoids that common hue. If it also
 # avoids the guard hues at the omitted contacts, its list has six hues.
 # Thus K7-e forces the exit gap equal unless an omitted contact matches.
 w=[6,6,0,0,1,2,3,4,5,7,8];assert all(w[u]!=w[v]for u,v in E)
 for u0,v0 in M:
  body,guard=u0,v0;u0=w[guard];D=[0]*n;D[x]=D[y]=6;D[a]=7;D[b]=8
  D[body]=u0
  for j,v1 in enumerate(sorted(I-{body})):D[v1]=j
  assert D[u]!=D[v] and all(D[s]!=D[t]for s,t in E)
  assert {e(s,t)for s,t in M if D[s]==D[t]}=={e(body,guard)}
 for q,r,L in zip(Q,d['rot'],d['body_pieces']):
  planar_rotation(n,q,r);union=set();body=set()
  for v0 in L:
   X=set(v0['body']);B=set(v0['pins']);E0=set(map(tuple,v0['edges']))
   assert not body&X and X<=I and B<=A and len(B)<=3
   assert E0=={f for f in q if set(f)&X} and all(set(f)<=X|B for f in E0)
   assert B=={y for f in E0 for y in f if y in A}
   body|=X;union|=E0
   planar_rotation(n+1,E0|{(u,n)for u in B},v0['extended_rotation'])
  assert body==I and union=={f for f in q if not set(f)<=A}
 print('Verified native reversible mixed fallback port:',n,len(E),sorted(M))
if __name__=='__main__':
 for d in json.loads(Path(__file__).with_name('ports.json').read_text()):check(d)
