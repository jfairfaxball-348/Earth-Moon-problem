#!/usr/bin/env python3
"""Replay the physical double tail and the exact-ten linked exclusion."""
from itertools import combinations,product
from pathlib import Path
import json
from controls import geom,word
from rotation import edge,edges
P=Path(__file__).resolve().parent
def K(U):return set(combinations(sorted(U),2))
def main():
 g=json.loads((P/'double-tail-native.json').read_text());d=json.loads((P/'double-tail-abstract.json').read_text())
 n=g['n'];E=geom(g);assert n==28 and len(E)==141
 w=g['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 a=d['tail'];old=d['old'];x,y=old['private'];C=old['bank'];A,B=old['A'],old['B']
 n0=old['n'];H=edges(old['edges'],n0);T=edges(a['edges'],a['n'])
 S=a['quota_refs'];J=a['base'];L=set(range(a['n']))-set(S+J)
 assert len(C)==4 and len(A)==len(B)==3
 assert K(C+[x,y])|K(A)|K(B)|{edge(u,v)for u,v in product(A,C+[x])}|{edge(u,v)for u,v in product(B,C+[y])}<=H
 assert len(S)==len(J)==3 and len(L)==5
 assert T==K(S)|K(J)|K(L)|{edge(u,v)for u,v in product(S+J,L)}
 M=[dict(a)for a in d['maps']];P0=set(range(n0));U=[]
 for m,R in zip(M,(A,B)):
  assert set(m)==set(range(a['n'])) and len(set(m.values()))==a['n']
  assert set(m.values())&P0=={m[u]for u in S}==set(R)
  P0.update(m.values())
  U.append([m[u]for u in J]);H|={edge(m[u],m[v])for u,v in T}
 assert P0==set(range(n))
 assert U==g['outer']==d['outer'] and H==E
 W=edges(d['edges'],n);word(d,W,10);assert len(W)==152
 extras=edges(d['required_heads'],n);cross=edges(d['required_cross'],n)
 assert extras=={edge(y,u)for u in U[0]}|{edge(x,u)for u in U[1]}
 assert cross=={edge(u,v)for u,v in product(*U)}
 delete=edges(d['omitted_old_comparisons'],n)
 assert delete=={edge(u,v)for u,v in product(A,B)}&E and len(delete)==4
 assert W==(H-delete)|extras|cross
 # The K6 old bank leaves a common pool of three hues in a nine-word.
 # Both outside tails need at least two hues from that pool: the
 # corresponding old triangle can export only its private alternate,
 # and actual head-to-tail spokes exclude that alternate.
 # Actual K6 between the tails would require four distinct pool hues.
 f=d['direct_linking'];p=f['p'];Y=set(f['clique'])
 assert len(Y)==8 and p not in Y and K(Y)<=W
 miss={q for q in Y if edge(q,p)not in W}
 assert set(map(int,f['obstructions']))==miss
 for k,(kind,R)in f['obstructions'].items():
  q=int(k);Z=set(R)-{p}
  assert kind=='K9' and len(Z)==8 and K(Z)<=W and not Z&Y
  assert all(edge(p,u)in W or edge(q,u)in W for u in Z)
 print('28/141 both sheets and proper nine-word; 28/152 exact ten but excluded by K9 linking')
if __name__=='__main__':main()
