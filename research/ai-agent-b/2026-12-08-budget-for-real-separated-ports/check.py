"""Check the labelled new true K8 chart and its component spoke capacities."""
import itertools as it,json,sys
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'2026-12-07-hajos-hinge-per-layer'))
from audit_split_capsules import verify_hajos
def E(L):return {tuple(sorted(f))for f in L}
def component_spokes(G):
    total=0
    for U in nx.connected_components(G):
        s=len(U);m=G.subgraph(U).number_of_edges()
        total+=1 if s==1 else min(s,3*s-3-m)
    return total
q=json.loads((P/'host-49-264.json').read_text());n=q['n'];R=set(q['roots']);D=set(q['donor']);P0=[E(q['edges_part1']),E(q['edges_part2'])];H=P0[0]|P0[1]
assert n==49 and len(R)==8 and len(D)==41 and n==len(R|D) and not R&D
assert len(H)==264 and not P0[0]&P0[1] and E(q['edges'])==H and E(it.combinations(R,2))<=H
n0,A=verify_hajos(q['donor_proof']);B=set.union(*A)
assert n0==41 and len(B)==197 and B=={f for f in H if set(f)<=D}
w=q['nine'];assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in H)
C=[];T=[]
for j,L in enumerate(P0):
    R0=nx.PlanarEmbedding();R0.set_data({u:q['rotations'][j][u]for u in range(n)});R0.check_structure()
    assert E(R0.edges())==L
    X=nx.Graph();X.add_nodes_from(D);X.add_edges_from(f for f in L if set(f)<=D)
    C.append(sorted(map(len,nx.connected_components(X))));T.append(component_spokes(X))
degree=[sum(u in f and bool(D&set(f)) for f in H)for u in sorted(R)]
assert sum(degree)==39 and min(degree)==3
print(n,len(H),list(map(len,P0)),degree,'donor components',C,'separated-port capacities',T)
