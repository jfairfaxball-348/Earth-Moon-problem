"""Check the incidence hypotheses of the no-external-guard theorem in the note."""
from pathlib import Path
import itertools as I,json
D=Path(__file__).parent
e=lambda u,v:tuple(sorted((u,v)))
cl=lambda U:{e(u,v)for u,v in I.combinations(U,2)}
bp=lambda U,V:{e(u,v)for u,v in I.product(U,V)}
for x in json.loads((D/'exact-ten.json').read_text()):
 F=set(map(tuple,x['edges']));a,q,r=x['selector']; B=set(x['selector_body'])
 K={u for u in B if all(e(u,v)in F for v in B-{u})};C=B-K
 assert len(K)==6 and len(C)==5
 assert sum(u in K for u in (a,q))==1
 a0,q0=(a,q)if a in K else (q,a)
 assert F&bp([r],B)==bp([r],B-{a0,q0})
 assert all(sum(e(u,v)in F for v in C-{u})==2 for u in C)
 t=next(T for T in I.combinations(sorted(C-{q0}),2)if e(*T)in F)
 assert cl(K|{r}|set(t))<=(F|{e(r,a0)})
 assert bp([r],C)<=(F|{e(r,q0)})
 for arm in x['arms']:
  if arm['type']!='hajo':continue
  R=arm['body'];W=[R[:8],R[:1]+R[8:]]
  z,w=arm['ports'];X=set(R)-{z,w};assert len(X)==13
  assert not set(R)&(B|{r}) and bp([a,q],X)<=F
  assert len(set(W[0])&set(W[1]))==1 and W[0][0]==W[1][0] and W[0][0] in X
  for T in W:
   m,=set(T)&{z,w};u,v=T[:2]
   assert m not in (u,v) and e(u,v) not in F
   assert (cl(T)-{e(u,v)})<=F
   assert F&cl(set(T)-{m}|{a,q})==cl(set(T)-{m}|{a,q})-{e(u,v)}
   assert e(r,m) in F
 print(x['num_vertices'],'sealed selector;',sum(h['type']=='hajo' for h in x['arms']),'two-guard Hajós arms')
