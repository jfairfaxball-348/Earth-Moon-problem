import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
def edge(u,v):return tuple(sorted((u,v)))
def clique(V):return {edge(*e)for e in I.combinations(V,2)}
def norm(W):
 H={}
 return tuple(H.setdefault(w,len(H))for w in W)
def cycle5(V,F):
 d={u:sum(u in e for e in F&clique(V))for u in V}
 return len(V)==5 and set(d.values())=={2}
def check():
 for d in json.loads((D/'relays.json').read_text()):
  Q=d['receiver'];a=d['probe'];b=d['removed_hue_marker'];P=[{tuple(e)for e in p}for p in d['pages']]
  F=verify_pages(d);n=d['n'];assert (n,len(F),list(map(len,P)))==(23,117,[59,58])
  W=d['word9'];assert len(W)==n and set(W)==set(range(9)) and all(W[u]!=W[v]for u,v in F)
  m={int(k):v for k,v in d['map'].items()};r,s=d['donor_ports']
  assert m[r]==a and m[s]==b and set(m.values())&set(range(Q['n']))=={a,b}
  donors=[{tuple(e)for e in q}for q in d['donor_source_pages']];H=set.union(*donors)
  assert len(H)==61 and edge(r,s)not in H and edge(a,b)not in F and W[a]!=W[b]
  U=set(d['donor_core'])
  assert all(edge(u,r)in H or edge(u,s)in H for u in U)
  K={u for u in U if all(edge(u,v)in H for v in U-{u})};R=U-K
  assert len(K)==6 and cycle5(R,H)
  B0=[{tuple(e)for e in q}for q in Q['pages']]
  j=Q['owner'];i,=[i for i in (0,1)if not any(r in e for e in donors[i])]
  assert all(a not in e for e in B0[j^1])
  assert all(P[x]==B0[x]|{edge(m[u],m[v])for u,v in donors[x^i^j]}for x in (0,1))
  K0=set(Q['body_clique']);R0=list(Q['body_rim']);old=verify_pages(Q);contacts=set(Q['contacts'])
  assert len(K0)==6 and all(edge(u,v)in old for u,v in I.product(K0,R0)) and cycle5(R0,old)
  x,=K0-contacts-{b};T=set(range(9));N=0
  for w0 in I.product(range(6,9),repeat=5):
   if norm(w0)!=tuple(v-6 for v in w0):continue
   W0=dict(zip(R0,w0));W0.update(zip(sorted(K0),range(6)))
   if any(W0[u]==W0[v]for u,v in old&clique(R0)):continue
   B=T-{W0[u]for u in contacts|{b}}
   assert len(B)==2 and W0[x]in B and len(B&{6,7,8})==1
   N+=1
  assert N==5
  print('23/117; true shared pins',a,b,'literal nonedge; retained marker',x,'plus exactly one remaining rim hue')
if __name__=='__main__':check()
