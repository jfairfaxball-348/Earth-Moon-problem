"""Check a concrete four-choice conditional hue gate with quiet physical probes."""
import json
from pathlib import Path
import networkx as nx
D=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text())
def e(u,v):return tuple(sorted((u,v)))
def es(a):return {e(*f)for f in a}
z=read(D/'actual-quiet-four-choice-gate.json');d=read(D/'singleton-nine-words.json')
base=read(D.parent/'2026-12-07-draw-a-k8-free-quiet-equality-donor'/'actual-split-K8-free-D20-98.json')
F=es(d['edges']);assert F==es(z['donor'])==es(base['edges_part1']+base['edges_part2'])
R=[es(z[f'edges_part{j}'])for j in (1,2)];H=set.union(*R);n=z['n']
assert not R[0]&R[1] and n==22 and list(map(len,R))==[57,57]
u,v=z['inputs'];g=z['guard'];assert (u,v,g)==(20,21,0)
assert {f for f in H if max(f)<20}==F
assert all(len(set(f)&{u,v})==1 for f in H-F)
S={x for f in H-F for x in f if x<20};W=set(range(20))-S
assert W=={11,13,14,18} and S==set(z['support'])
for J in R:
    G=nx.Graph(sorted(J));G.add_nodes_from(range(n));b,C=nx.check_planarity(G);assert b;C.check_structure()
    G.remove_node(g);assert not nx.has_path(G,u,v)
word=z['colouring9'];assert len(word)==22 and set(word)<=set(range(9)) and all(word[a]!=word[b]for a,b in H)
assert d['minimal_classes']==[[w]for w in range(20)]and len(d['nine_words'])==20
for w,c in enumerate(d['nine_words']):
    assert len(c)==20 and set(c)<=set(range(9)) and [a for a,t in enumerate(c)if t==8]==[w]
    assert all(c[a]!=c[b]for a,b in F)
    if w in W:
        c=c+[8,8];assert all(c[a]!=c[b]for a,b in H)
assert (0,21)in R[0]and (0,20)not in H
print('22/114, two quiet layers 57+57, exact matching-hue exits 11,13,14,18')
