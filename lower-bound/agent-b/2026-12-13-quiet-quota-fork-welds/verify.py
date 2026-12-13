#!/usr/bin/env python3
"""Replay both actual sheets and each selected port of the same 12/55 graph."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation import edge,edges,sheet
def K(V):return set(combinations(sorted(V),2))
def run(d):
 n=d['n']; B=d['bank'];x,y=d['private'];A=d['A'];C=d['B']
 assert n==12 and sorted(B+[x,y]+A+C)==list(range(n))
 assert len(A)==len(C)==3 and len(B)==4
 E=edges(d['edges'],n)
 Q=[edges(p,n)for p in d['pages']]
 for q,r in zip(Q,d['rot']):sheet(n,q,r)
 assert len(E)==55 and not Q[0]&Q[1] and E==Q[0]|Q[1]
 P=K(B+[x,y])|K(A)|K(C)|{edge(u,v)for u,v in product(A,B+[x])}|{edge(u,v)for u,v in product(C,B+[y])}
 assert P<=E and E-P<={edge(u,v)for u,v in product(A,C)}
 assert any({edge(u,v)for u in A}<=E for v in C)
 w=d['word8'];assert set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in E)
 # Each side plus its five bank neighbours is a literal K8. In any
 # nine-word, if neither side uses its opposite private colour then
 # both triangles use the same three residual hues. The physical
 # whole row refutes that assignment. The other three modes extend.
 assert set(d['modes'])=={'1','2','3'}
 for mode,w in d['modes'].items():
  assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
  assert int(mode)==(w[y]in {w[u]for u in A})+2*(w[x]in {w[u]for u in C})
 assert len(d['rot'])==len(d['ghosts'])==len(d['ghost_rot'])==2
 for h,(q,g,r)in enumerate(zip(Q,d['ghosts'],d['ghost_rot'])):
  G={edge(u,n+i)for i,S in enumerate((A,C))if d['ports'][i]>>h&1 for u in S}
  assert G==edges(g,n+2)
  sheet(n+2,q|G,r)
 print(n,len(E),[len(q)for q in Q],d['ports'],sorted(d['modes']))
def weld(d):
 n=d['n']; E=edges(d['edges'],n); Q=[edges(q,n)for q in d['pages']]
 assert n==20 and len(E)==98 and not Q[0]&Q[1] and E==Q[0]|Q[1]
 for q,r in zip(Q,d['rot']):sheet(n,q,r)
 old=d['B_source'];run(old)
 q0=d['A_source'];T=q0.get('quota_refs',q0.get('refs'));R=q0['base']
 G=set(range(q0['n']))-set(T+R);F=dict(d['map'])
 assert set(F)==set(range(q0['n'])) and len(set(F.values()))==q0['n']
 A0=K(T)|K(R)|K(G)|{edge(u,v)for u,v in product(T+R,G)}
 assert len(T)==len(R)==3 and len(G)==5
 assert A0==edges(q0['edges'],q0['n'])
 assert {F[u]for u in T}==set(old[d['joint_shore']])==set(F.values())&set(range(old['n']))
 assert [F[u]for u in R]==d['fresh_rim']
 assert E==edges(old['edges'],old['n'])|{edge(F[u],F[v])for u,v in A0}
 w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 print('A/B quiet quota weld',d['joint_shore'],n,len(E),[len(q)for q in Q])

if __name__=='__main__':
 for d in json.loads(Path(__file__).with_name('ports.json').read_text()):run(d)
 for d in json.loads(Path(__file__).with_name('welds.json').read_text()):weld(d)
