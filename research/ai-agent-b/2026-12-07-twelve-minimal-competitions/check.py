"""Verify the chromatic proof from minimal choices and the physical partial fold."""
import gzip,itertools,json,runpy
from pathlib import Path
import networkx as nx
d=Path(__file__).resolve().parent
q=runpy.run_path(str(d.parent/'2026-12-06-path-of-three-nands'/'check.py'))
L=runpy.run_path(str(d.parent/'2026-12-06-arbitrary-signed-clause-expansion'/'check.py'))
def e(u,v):return tuple(sorted((u,v)))
def get(z):return [set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
raw=json.loads(gzip.decompress((d/'bundle.json.gz').read_bytes()))
def target(z):
 root=z['root'];assert get(root)==q['P'] and list(map(tuple,root['ports']))==q['U']
 L0=root['n'];R=get(root);s=L['root'](z['positive']);outs=[];groups=[];seen=set(range(L0))
 for v,(M0,j) in zip(root['ports'],z['base_setup'],strict=True):
  M={int(u):w for u,w in M0.items()};i=s['seam']
  assert len(set(M.values()))==10 and set(M.values())&seen==set(v)=={M[w]for w in s['U'][i]};seen|=set(M.values())
  R=[X|{e(M[a],M[b])for a,b in s['P'][j^k]}for k,X in enumerate(R)]
  H=[e(M[u],M[v])for h,(u,v)in enumerate(s['U'])if h!=i]
  groups.append(list(range(len(outs),len(outs)+len(H))));outs.extend(H)
 assert seen==set(range(46));L['plane'](46,R);assert R==[set(map(tuple,W))for W in z['base_pages']]
 assert outs==list(map(tuple,z['flags'])) and groups==z['groups']
 choices={p for a,b in ((0,1),(0,3),(2,3))for p in itertools.product(groups[a],groups[b])}
 assert choices==set(map(tuple,z['anti']))and len(choices)==12
 for x in itertools.product((0,1),repeat=8):
  if all(any(x[i]for i in groups[a]+groups[b])for a,b in ((0,2),(1,3),(0,3))):
   assert any(x[i]and x[j]for i,j in choices)
 b=z['nand'];b['bad']=1;t=L['root'](b);E=R[0]|R[1]
 for row in z['attach']:
  S={int(u):v for u,v in row['map'].items()};i,j=row['opposed'];assert (i,j)in choices
  assert [e(S[u],S[v])for u,v in t['U']]==[outs[i],outs[j]]
  assert len(set(S.values()))==t['n'] and set(S.values())&seen==set(outs[i]+outs[j]);seen|=set(S.values())
  E|={e(S[u],S[v])for Q in t['P']for u,v in Q}
 assert {tuple(w['opposed'])for w in z['attach']}==choices
 assert len(z['attach'])==12 and seen==set(range(z['n']))and E==set(map(tuple,z['edges']))
 c=z['colouring10'];assert len(c)==z['n']and max(c)==9 and min(c)>=0 and all(c[u]!=c[v]for u,v in E)
 print('Exact-ten target:',z['n'],len(E),'edges; all twelve minimal choices forbidden.')
 return E
z=raw['lift'];E=target(z['target']);P=get(z);L['plane'](z['n'],P);L['colour_ok'](z['n'],P,z['colouring9'])
J=z['quotient_map'];assert len(J)==z['n']and set(J)==set(range(z['target']['n'])) and {e(J[u],J[v])for u,v in P[0]|P[1]}==E
print('Physical partial fold:',z['n'],len(P[0]|P[1]),'edges, with proper nine-colouring.')
