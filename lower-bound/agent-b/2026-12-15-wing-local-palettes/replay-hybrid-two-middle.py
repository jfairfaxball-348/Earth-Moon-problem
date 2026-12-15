"""Replay a shared middle donor carrying two independent flag triples."""
import json
from pathlib import Path
from itertools import product
import networkx as nx
ROOT=Path(__file__).resolve().parent
def load(name):return json.loads((ROOT/name).read_text())
def es(p):return set(map(tuple,p))
def e(u,v):return tuple(sorted((u,v)))
O=load('Achain31-wing-base-control.json');B0=ROOT.parent/'2026-12-15-critical-ternary-carriers';S=json.loads((B0/'double-cover82-quiet.json').read_text());G=json.loads((B0/'critical-donor-17.json').read_text())
F=es(G['edges']);T=[tuple(q)for q in S['guards']] if isinstance(S['guards'][0],list)else [tuple(S['guards'][:3]),tuple(S['guards'][3:])]
assert F=={e for e in es(S['edges'])if e[1]<17}
for B in T:assert {v for v,w in es(S['edges'])if w in B}==set(range(17))
D=load('hybrid-two-middle-base.json');seams=D['seams'];maps=D['maps'];C=D['contact_flags']
cuts=[tuple(q['cut'])for q in seams]
assert set(cuts)=={(0,13),(1,7)} and set(cuts)<=F
assert C[1:3]==[list(q)for q in T]
# In the twice-cut middle, each 7-clique consumes all 7 hues. Anchor 2
# can copy only sites 5 and 12 respectively, but those sites are adjacent.
L=set(range(3,10));R=set(range(10,17));J=F-set(cuts)
assert all(e(a,b)in J for B in (L,R)for a in B for b in B if a<b)
assert {v for v in L if e(2,v)not in J}=={5} and {v for v in R if e(2,v)not in J}=={12}
assert (5,12)in J
P0=[es(p)-set(cuts)for p in S['pages']]
for i,j in enumerate((0,2)):
 U=set(O['wing_labels'][j])|set(O['pairs'][j]);M=dict(maps[i]);r,b=[(5,2),(11,23)][i]
 root=seams[i]['root'];u,=set(cuts[i])-{root}
 assert set(M)==U and len(set(M.values()))==len(U) and {v for v in M.values()if v<23}=={root}
 bridge=tuple(seams[i]['bridge']);assert M[r]==root and bridge==e(M[b],u) and [M[v]for v in O['pairs'][j]]==C[3*i]
 for h,p in enumerate(O['pages']):
  P0[h^seams[i]['flip']]|={e(M[v],M[w])for v,w in p if {v,w}<=U}
 P0[seams[i]['owner']].add(bridge)
for mode,counts in [('base',(123,113)),('comparison',(124,113))]:
 A=load(f'hybrid-two-middle-{mode}.json');P=[q.copy()for q in P0]
 if mode=='comparison':
  j,u,v=A['edge'];assert u in C[1]and v in C[2];P[j].add(e(u,v))
 else:assert A['edge']is None
 Q=list(map(es,A['pages']));E=es(A['edges'])
 assert P==Q and not P[0]&P[1]and P[0]|P[1]==E and tuple(map(len,P))==counts and A['n']==47
 for j,q in enumerate(P):
  B=nx.PlanarEmbedding();B.set_data(dict(enumerate(A['rot'][j])));B.check_structure()
  assert {e(u,v)for u,v in B.edges}==q
 assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
 W=A['flag_words'];dead=set()
 for a,b,c,d in product((0,1),repeat=4):
  if (a and d and (b or c))or(mode=='comparison'and b and c):dead.add(''.join(map(str,(a,b,c,d))))
 universe={''.join(map(str,p))for p in product((0,1),repeat=4)}
 assert set(W)==universe-dead
 for z,w in W.items():
  assert len(w)==47 and all(0<=x<9 for x in w)and all(w[u]!=w[v]for u,v in E)
  assert z==''.join(str(int(len({w[u]for u in T0})==1))for T0 in C)
  if z[1:3]=='11':assert w[C[1][0]]==w[C[2][0]]
 print(mode,len(E),counts,'exact nine and',len(W),'flag states')
