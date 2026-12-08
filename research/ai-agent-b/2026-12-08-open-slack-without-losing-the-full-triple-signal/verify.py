"""Check the native drawing and its full three-seat nine-colour implication."""
import argparse
import itertools as it
import json
from pathlib import Path
import subprocess
import tempfile
import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver

p=argparse.ArgumentParser()
p.add_argument('--drat-trim')
a=p.parse_args()
D=Path(__file__).parent
q=json.loads((D/'native-triple-19-93.json').read_text())
old=json.loads((D/'source-controls.json').read_text())

def edge(u,v):
    return tuple(sorted((u,v)))
def es(x):
    return {edge(*f) for f in x}
def word(w, k, E):
    assert len(w)==19 and all(0<=c<k for c in w)
    assert all(w[u]!=w[v] for u,v in E)

n=q['n']
P=[es(q[f'edges_part{i}']) for i in (1,2)]
U=P[0]|P[1]
assert n==19 and len(U)==93 and list(map(len,P))==[44,49]
assert not P[0]&P[1] and U==es(q['edges']) and U<es(old['edges'])
assert es(old['edges'])-U==es(q['deleted']) and len(q['deleted'])==8
for j,L in enumerate(P):
    G=nx.Graph(L);G.add_nodes_from(range(n))
    ok,R=nx.check_planarity(G);assert ok;R.check_structure()
    W=nx.PlanarEmbedding();W.set_data(dict(enumerate(q['rotations'][j])))
    W.check_structure();assert es(W.edges)==L
assert all(edge(u,v) in U for u,v in it.combinations([0,3,5,8,9,10,13,18],2))
word(q['eight'],8,U)
I=sorted(es(q['inputs']));assert set(I)==es(old['input_pairs'])
T=sorted(q['triple']);assert T==sorted(old['triple'])
assert not set(I)&U and not es(it.combinations(T,2))&U
word(old['triple_word'],9,U|set(I))
assert len({old['triple_word'][v]for v in T})==1
for f0,controls in old['input_words_by_output'].items():
    f=tuple(map(int,f0.split(',')))
    for j,w in enumerate(controls):
        word(w,9,U|{f,I[1-j]})
        u,v=I[j];assert w[u]==w[v]

for f in it.combinations(T,2):
    E=U|set(I)|{f}
    g=nx.Graph(sorted(E))
    clique=max((tuple(sorted(Z)) for Z in nx.find_cliques(g)),key=lambda Z:(len(Z),Z))
    if len(clique)>=10:
        print(f, 'incompatible by literal K10')
        continue
    F=CNF()
    def v(u,c):return 9*u+c+1
    for u in range(n):
        F.append([v(u,c)for c in range(9)])
        F.extend([-v(u,c),-v(u,d)]for c,d in it.combinations(range(9),2))
    F.extend([-v(u,c),-v(w,c)]for u,w in sorted(E)for c in range(9))
    # Only fixes names of colours within a literal clique.
    F.extend([v(u,c)]for c,u in enumerate(clique))
    with Solver(name='g4',bootstrap_with=F.clauses,with_proof=bool(a.drat_trim))as s:
        assert s.solve() is False
        proof=s.get_proof() if a.drat_trim else None
    if a.drat_trim:
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp); x=d/'colour.cnf'; y=d/'colour.drat'
            F.to_file(x);proof=proof or []
            if not proof or proof[-1].strip()!='0':proof.append('0')
            y.write_text(chr(10).join(proof)+chr(10))
            r=subprocess.run([a.drat_trim,str(x),str(y)],check=True,text=True,capture_output=True)
            assert 's VERIFIED' in r.stdout
        print(f, 'incompatible, independent DRAT replay passed')
    else:
        print(f, 'incompatible by SAT replay')
print('Exact eight; 44+49 planar edges; both unequal inputs force all three outputs equal in nine colours.')
