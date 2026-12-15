"""Replay the native hybrid with an all-four-state K8-free middle wing."""
from pathlib import Path
from itertools import product
import json,networkx as nx
P=Path(__file__).resolve().parent
def load(p):return json.loads(p.read_text())
def es(p):return set(map(tuple,p))
def e(a,b):return tuple(sorted((a,b)))
old=load(P/'Achain31-wing-base-control.json')
base=load(P/'hybrid-wing17-base.json');M=base['maps'];seams=base['seams']
donor=load(P.parent/'2026-12-15-critical-ternary-carriers'/'critical-donor-17.json')
centre=load(P.parent/'2026-12-15-critical-ternary-carriers'/'quiet-nand-20.json')
F=es(donor['edges'])
assert {e for e in es(centre['edges']) if e[1]<17}==F
assert len(F)==82 and centre['guards']==[17,18,19]
assert sorted(v for v,w in es(centre['edges']) if w>=17)==list(range(17))
assert len({v for e in F for v in e})==17
cuts=[tuple(q['cut'])for q in seams]; B=[tuple(q['bridge'])for q in seams]
assert len(set(cuts))==2 and set(cuts)<=F
T=base['contact_flags'];assert T[1]==[17,18,19]
Q=[es(p)-set(cuts)for p in centre['pages']]
for i,idx in enumerate((0,2)):
 G=set(old['wing_labels'][idx])|set(old['pairs'][idx])
 f=dict(M[i]);a,b=[(5,2),(11,23)][i];root=seams[i]['root'];far,=set(cuts[i])-{root}
 assert len(f)==len(G) and set(f)==G and len(set(f.values()))==len(G)
 assert {v for v in f.values()if v<20}=={root} and f[a]==root and B[i]==e(f[b],far)
 assert sorted(f[x]for x in old['pairs'][idx])==T[idx]
 for j,p in enumerate(old['pages']):
  Q[j^seams[i]['flip']]|={e(f[u],f[v])for u,v in p if {u,v}<=G}
 Q[seams[i]['owner']].add(B[i])
assert set.union(*Q)==es(base['edges'])
def check(label,adds,dead,counts):
 D=load(P/f'hybrid-wing17-{label}.json');n=D['n'];E=es(D['edges']);P0=list(map(es,D['pages']))
 R=[p.copy()for p in Q]
 for i in adds:R[seams[i]['owner']].add(cuts[i])
 assert n==44 and E==set.union(*R) and P0==R and not R[0]&R[1]
 assert list(map(len,R))==counts and max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
 assert T==D['contact_flags'] and M==D['maps'] and seams==D['seams']
 for j,p in enumerate(P0):
  A=nx.PlanarEmbedding();A.set_data(dict(enumerate(D['rot'][j])));A.check_structure()
  assert {e(u,v)for u,v in A.edges}==p
 W=D['flag_words'];assert set(W)=={''.join(map(str,s))for s in product((0,1),repeat=3)}-set(dead)
 assert set(D['dead'])==set(dead)
 for s,w in W.items():
  assert len(w)==n and all(0<=v<9 for v in w)and all(w[u]!=w[v]for u,v in E)
  assert s==''.join(str(int(len({w[v]for v in S})==1))for S in T)
 print(label,n,len(E),counts,'K8-free and exact nine',sorted(W))
check('base',[],['111'],[112,107])
check('left-closing',[0],['011','111'],[112,108])
check('right-closing',[1],['110','111'],[113,107])
check('both-closing',[0,1],['010','011','110','111'],[113,108])
