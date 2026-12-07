"""Remove unused literal donors without losing the two-bin chromatic proof."""
import argparse,collections as co,itertools as it,json
from pathlib import Path
from audit_asymmetric_apex import H11,color,clique,e,planarity

def minimum(z,retain=0):
 q=z['target'];T=set(map(tuple,q['edges']));M=z['quotient_map']
 old=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
 if 'frame' in q:
  A=q['chain'];h=A['apex'];g=A['guard'];L=q['label_map'];F={e(L[u],L[v])for u,v in q['frame']};R=set(L[A['n']:])
  acts=[L[u]for u in q['centres']];Ds=[set(map(tuple,B['donor_edges']))for B in q['bins']]
  old_chain=A['n'];head=q['trace'][0]['removed'];init=clique(range(old_chain,old_chain+8))
  trace=[(e(*B['removed']),B['fresh'],B['first'])for B in q['trace']]
  init_target={e(L[u],L[v])for u,v in init};Z=[(e(*(L[u]for u in ab)),[L[u]for u in fresh],[L[u]for u in side])for ab,fresh,side in trace]
 else:
  A=q['actual_chain'];h=A['apex'];g=A['guard'];U=q['actual_core_cut'];X=q['core_map']
  Ds=[set(map(tuple,B['edges']))for B in q['bins']];acts=list(q['centres'])
  removed=e(*(X[u]for u in U['ends']))
  init_target={e(X[u],X[v])for u,v in U['wing']if U['apex']not in (u,v)}|{removed}
  F=init_target.copy()
  Z=[(e(*t['missing']),t['fresh'],t['first'])for t in q['trace']]
  for ab,D,I in Z:
   F.remove(ab);F|=clique(D)|{e(ab[0],u)for u in I}|{e(ab[1],u)for u in set(D)-set(I)}
   # The stored split is oriented by the named missing endpoints.
  R={u for f in F for u in f}
 bases=set.union(*Ds);bags=[];guards={e(h,g)}
 for D,B in zip(Ds,q['bins'],strict=True):
  W=H11(D,h);A=set(B['anchors']);J=set(B['bag']);assert g not in W and h in A and A|set(B['private'])==W and not J&A
  guards|={e(g,u)for u in W-J};bags.append(J)
 assert len(acts)==2 and not bags[0]&bags[1] and set(acts)<=R
 E=bases|guards|F|{e(h,u)for u in R}|{e(g,u)for u in R-set(acts)}|{e(y,u)for y,W in zip(acts,bags,strict=True)for u in W}
 assert E<=T
 if retain:
  qsource=q.get('literal_seed',q.get('chain',{}).get('pages'))
  if qsource:
   V0=q.get('literal_prefix',list(range(q.get('chain',{}).get('n',len(M)))))
   E|={e(V0[u],V0[v])for W in qsource for u,v in W if e(V0[u],V0[v])in T and retain==2 or e(V0[u],V0[v])in T and {V0[u],V0[v]}<={u for f in E for u in f}}
 V=sorted({u for f in E for u in f});L={u:i for i,u in enumerate(V)}
 R0=[{(u,v)for u,v in W if e(M[u],M[v])in E}for W in old]
 A0=sorted({u for W in R0 for f in W for u in f});I={u:i for i,u in enumerate(A0)}
 Y=[{e(I[u],I[v])for u,v in W}for W in R0];newM=[L[M[u]]for u in A0];Q={e(L[u],L[v])for u,v in E}
 assert {e(newM[u],newM[v])for W in Y for u,v in W}==Q
 def pp(W):return sorted(e(L[u],L[v])for u,v in W)
 spec=dict(n=len(V),edges=sorted(Q),colouring10=[q['colouring10'][u]for u in V],
           guard=L[g],apex=L[h],centres=[L[u]for u in acts],donors=[pp(W)for W in Ds],
           bins=[list(sorted(L[u]for u in W))for W in bags],frame_edges=pp(F),initial_body=pp(init_target),
           frame_trace=[[list(e(L[u],L[v])),[L[u0]for u0 in J],[L[u0]for u0 in W]]for (u,v),J,W in Z],original_labels=V,
           literal_prefix=[],literal_seed=[[],[]])
 if z.get('colouring9') is None:c=None
 else:c=[z['colouring9'][u]for u in A0]
 out=dict(n=len(newM),edges_part1=sorted(Y[0]),edges_part2=sorted(Y[1]),colouring9=c,quotient_map=newM,target=spec,
          original_physical_labels=A0,source_order=z['n'],source_target=q['n'])
 verify(out)
 return out

def verify(z):
 q=z['target'];E=set(map(tuple,q['edges']));h=q['apex'];g=q['guard'];F=set(map(tuple,q['initial_body']));V={u for f in F for u in f}
 if len(V)==8:assert F==clique(V)
 else:
  W=H11(F|{e(h,u)for u in V},h)
  assert len(V)==10 and W==V|{h}
 for f,J,A in q['frame_trace']:
  u,v=f;I=set(J);P=set(A);assert I.isdisjoint(V) and len(I)==7 and P and P<I
  F.remove(e(u,v));F|=clique(I)|{e(u,x)for x in P}|{e(v,x)for x in I-P};V|=I
 assert F==set(map(tuple,q['frame_edges']))
 assert (h not in V and g not in V and h!=g)
 assert F|{e(u,h)for u in V}|{e(u,g)for u in V-set(q['centres'])}|{e(g,h)}<=E
 for W,J,c in zip(q['donors'],q['bins'],q['centres'],strict=True):
  W=set(map(tuple,W));U=H11(W,h);J=set(J);assert J<=U-{h,g} and g not in U
  assert W|{e(u,g)for u in U-J}|{e(u,c)for u in J}<=E
 color(q['colouring10'],10,q['n'],E)
 P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];planarity(P,z['n']);M=z['quotient_map']
 assert {e(M[u],M[v])for W in P for u,v in W}==E
 if z['colouring9']is not None:
  U=set.union(*P);color(z['colouring9'],9,z['n'],U)
  by=co.defaultdict(list)
  for u,v in enumerate(M):by[v].append(u)
  for D in q['donors']:
   V=sorted({u for f in D for u in f})
   assert any(all(e(A[u],A[v])in U for u,v in D)
     for W in it.product(*(by[u]for u in V)) for A in [dict(zip(V,W,strict=True))])
 return q['n'],len(E),z['n'],[len(W)for W in P]

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('roots',type=Path,nargs='+');p.add_argument('--out',type=Path);p.add_argument('--verify',action='store_true');a=p.parse_args()
 if a.out:a.out.mkdir(exist_ok=True,parents=True)
 for f in a.roots:
  z=json.loads(f.read_text())
  if a.verify:print(f.name,verify(z),flush=True);continue
  for r in (0,1):
   q=minimum(z,r)
   print(f.name,r,verify(q),flush=True)
   (a.out/f'skeleton-{r}-{f.name}').write_text(json.dumps(q))
