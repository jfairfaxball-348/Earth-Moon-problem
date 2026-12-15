"""Replay a real relay across a shared guard/body edge, including strict colour cuts."""
from pathlib import Path
import json,networkx as nx
from itertools import product
ROOT=Path(__file__).resolve().parent
W=ROOT.parent/'2026-12-15-wing-local-palettes'
C=ROOT.parent/'2026-12-15-critical-ternary-carriers'
def load(path):return json.loads(path.read_text())
def es(q):return set(map(tuple,q))
def e(a,b):return tuple(sorted((a,b)))
def graph(n,q):
 G=nx.Graph(sorted(q));G.add_nodes_from(range(n));return G
def flags(w,T):return ''.join(str(int(len({w[u]for u in a})==1))for a in T)
def word(w,n,E):
 return len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
F=es(load(C/'critical-donor-17.json')['edges'])
old=load(W/'Achain31-wing-base-control.json')
D=load(ROOT/'crossed-double-wing-relay.json');B=D['source_charts'];M=dict(D['second_map'])
for i,S in enumerate(B):
 mid=load(C/S['central']);q,u,x=S['quiet'],S['root'],S['exposed']
 assert (i,mid['n'],S['n'],S['central'])in [(0,20,44,'quiet-nand-20.json'),(1,23,47,'double-cover82-quiet.json')]
 if i==0:
  assert S['flags'][1:2]==[[17,18,19]]
 else:
  assert S['flags'][1:3]==[[17,18,19],[20,21,22]]
 oldmid=es(mid['edges'])
 assert {e for e in oldmid if e[1]<17}==F
 for g in S['flags'][1:-1]:assert {u for u,v in oldmid if v in g}==set(range(17))
 pairs=[tuple(v['cut'])for v in S['seams']]
 assert len(pairs)==2 and set(pairs)<=F and set(pairs[0])=={u,x}
 Q=[es(s)-set(pairs)for s in mid['pages']]
 for j,lane in enumerate((0,2)):
  use=set(old['wing_labels'][lane])|set(old['pairs'][lane]);H=dict(S['maps'][j])
  s=S['seams'][j];r,b=[(5,2),(11,23)][j];root=s['root'];v,=set(pairs[j])-{root}
  assert set(H)==use and len(set(H.values()))==len(H)
  assert H[r]==root and {x for x in H.values()if x<mid['n']}=={root}
  assert [H[a]for a in old['pairs'][lane]]==S['flags'][-1 if j else 0]
  face=dict(tuple(a)for a in S['maps'][j])
  for k,p in enumerate(old['pages']):
   Q[k^s['flip']]|={e(H[a],H[b])for a,b in p if {a,b}<=use}
  assert tuple(s['bridge'])==e(H[b],v)
  Q[s['owner']].add(tuple(s['bridge']))
 assert Q==list(map(es,S['pages'])) and not Q[0]&Q[1]
 assert e(q,u)in Q[0] and all(q not in a for a in Q[1])
 assert all(nx.check_planarity(graph(S['n'],p))[0]for p in Q)
 assert nx.check_planarity(graph(S['n'],Q[1]|{e(u,x)}))[0]
f,g=B;tail=[list(map(es,S['pages']))for S in B]
assert len(M)==g['n'] and len(set(M.values()))==g['n']
assert set(range(f['n']))&set(M.values())=={f['quiet'],f['root']}
assert M[g['quiet']]==f['quiet']and M[g['root']]==f['root']
assert D['flags']==f['flags']+[[M[v]for v in Q]for Q in g['flags']]
P0=[a|{e(M[u],M[v])for u,v in b}for a,b in zip(*tail)]
assert not P0[0]&P0[1]
x=e(f['exposed'],M[g['exposed']]);assert tuple(D['comparison'])==x and x not in set.union(*P0)
Q=[P0[0],P0[1]|{x}];assert Q==list(map(es,D['pages']))
E=es(D['edges']);n=D['n'];assert n==89 and len(E)==455 and E==Q[0]|Q[1]
assert list(map(len,Q))==[230,225] and max(map(len,nx.find_cliques(graph(n,E))))==7
for j,p in enumerate(Q):
 A=nx.PlanarEmbedding();A.set_data(dict(enumerate(D['rot'][j])));A.check_structure()
 assert {e(u,v)for u,v in A.edges}==p
w=D['word9'];assert word(w,n,E)and flags(w,D['flags'])=='0000000'
before=D['prior_rejected_words'];assert set(before)=={'0110101','0110011','0110111'}
def cut(t):return t[1]=='1' and t[2]=='1' and (t[4]=='1'or t[5]=='1') and t[6]=='1'
for z,w in before.items():
 assert cut(z) and word(w,n,E-{x})and flags(w,D['flags'])==z and w[x[0]]==w[x[1]]
# For any proposed post-edge word satisfying cut(z), each activated
# far outer wing equates its root to its cut endpoint. Its bridge then
# forces that end of the middle cut different. A central activation
# leaves at most eight hues in the twice-cut rank-nine middle, so the
# remaining cut must be monochromatic. In both charts that cut starts
# at the SAME old root. Thus the added comparison would be monochromatic.
for S in [f,g]:
 assert S['root']==S['seams'][0]['root']
 assert S['exposed'] in S['seams'][0]['cut'] and S['exposed']!=S['root']
 # The same outer-and-middle cut argument at eight, with no guard
 # assumptions, proves the retained old Hajós graph needs nine.
all3={''.join(q)for q in product('01',repeat=3)}-{'111'}
all4={''.join(q)for q in product('01',repeat=4)if not(q[0]==q[3]=='1'and '1'in q[1:3])}
stock={a+b for a in all3 for b in all4}
after=D['compatible_words']
assert len(stock)==91 and set(after)==stock-set(before) and len(after)==88
for z,w in after.items():
 assert word(w,n,E) and flags(w,D['flags'])==z and not cut(z)
print('89/455 [230+225], K8-free and exactly nine; three actual before-words rejected across a real shared seam')
print('exact joint seven-flag atlas: 91 before, 88 after')
