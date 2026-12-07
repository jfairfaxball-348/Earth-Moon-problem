"""Regenerate and verify the two improved isolated donor charts on original labels.
Run ../replay.py first, then run this file. No global partition claim."""
import json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
D=json.loads((p.parent/'baseline.json').read_text())
E={tuple(e) for e in D['edges']}
B=[set(map(tuple,L)) for L in D['pages']]
M=set(map(tuple,D['missing']))
words={
10:'1011101110000000000010121010100011001110000001101101000101100011010110011001110101111111111110001200010100',
44:'0101111011100010001100110000000111001111110011110001101000010111011000110100111000100101111000111010112000'}
for z,F in [(10,{1,2,8,9}),(27,{3,5,7,9}),(44,{0,2,6,8})]:
 U=sorted(F|set(range(z,z+17)))
 L=sorted(e for e in E if set(e)<=set(U))
 assert len(U)==21 and len(L)==106
 old=[0 if e in B[0] else 1 if e in B[1] else 2 for e in L]
 (p/f'module-{z}.txt').write_text('21 106\n'+''.join(f'{U.index(u)} {U.index(v)} {s}\n' for (u,v),s in zip(L,old)))
 (p/f'module-{z}-map.json').write_text(json.dumps(U))
 if z not in words: continue
 w=words[z];assert len(w)==len(L)
 P=[{e for e,s in zip(L,w) if s==str(i)} for i in range(2)]
 assert not P[0]&P[1]
 R=[]
 for page in P:
  G=nx.Graph();G.add_nodes_from(U);G.add_edges_from(page)
  ok,emb=nx.check_planarity(G);assert ok;emb.check_structure();R.append(emb.get_data())
 placed=P[0]|P[1];missing=set(L)-placed
 assert len(placed)=={10:104,44:105}[z]
 print(z,'old',len(set(L)-M),'new',len(placed),'restored',sorted(M&placed),'missing',sorted(missing))
 (p/f'module-chart-{z}.json').write_text(json.dumps({'module':z,'vertices':U,'target_edges':L,'pages':[sorted(Q) for Q in P],'missing':sorted(missing),'rotations':R}))
