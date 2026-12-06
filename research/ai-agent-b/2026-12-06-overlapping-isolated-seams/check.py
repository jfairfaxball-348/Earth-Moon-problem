"""Replay a shared-label isolated interface and both virtual edge attachments."""
import itertools,json,runpy
from pathlib import Path
p=Path(__file__).resolve().parent
d=p.parent/'2026-12-06-unconditional-virtual-distinction'
L=runpy.run_path(str(d/'check.py'))
e=L['e'];pages=L['pages'];plane=L['planar']
def load(q):return json.loads(q.read_text())
v=load(d/'one-sided.json')
for f,k in [('one-virtual-port.json',1),('two-virtual-ports.json',2)]:
 z=load(p/f);b=z['source_tile'];P=pages(b);U=list(map(tuple,b['ports']))
 assert b['n']==10 and len(P[0]|P[1])==39
 assert P[0]|P[1]==set(itertools.combinations(range(10),2))-set(U) and len(U)==6
 assert list(map(tuple,b['simultaneous_isolated_seams']))==[(8,9),(0,9)]
 assert all(9 not in q for q in P[0])and all(0 not in q and 8 not in q for q in P[1])
 seen=set()
 for x,c in b['phase_projection']:
  L['L']['colour_ok'](b['n'],P,c);assert tuple(x)==tuple(int(c[u]==c[v])for u,v in U);seen.add(tuple(x))
 assert seen=={x for x in itertools.product((0,1),repeat=6)if any(x)and not (x[5] and (x[0] or x[4]))}
 assert len(seen)==39
 assert z['virtual_donor']==v
 W=[S.copy()for S in P];V=set(range(10));s,t=v['isolated'];u=(23-s)
 assert len(z['attachments'])==k
 for r,a in zip([0,8],z['attachments']):
  D={int(u):v for u,v in a['map'].items()}
  assert a['parent_pair']==[r,9]and D[s]==9 and D[u]==r and a['flip']==t
  assert len(set(D.values()))==13 and set(D.values())&V=={r,9}
  V|=set(D.values())
  for j in (0,1):W[j]|={e(D[u],D[v])for u,v in pages(v)[j^t]}
 assert W==pages(z);plane(z)
 if k==1:
  assert z['protected_isolated_seam']==[8,9]
  assert all(9 not in q for q in W[0])and all(8 not in q for q in W[1])
 R=list(map(tuple,z['ports']));assert R==U[:6-k]
 Q=set()
 for x,c in z['phase_projection']:
  L['L']['colour_ok'](z['n'],W,c)
  assert tuple(x)==tuple(int(c[u]==c[v])for u,v in R);Q.add(tuple(x))
 assert Q==set(itertools.product((0,1),repeat=6-k))-{(0,)*(6-k)}
 assert (0,9)not in W[0]|W[1] and (k==1 or (8,9)not in W[0]|W[1])
 print(z['n'],len(W[0]|W[1]),len(R),'positive flags with',len(Q),'literal phase witnesses')
