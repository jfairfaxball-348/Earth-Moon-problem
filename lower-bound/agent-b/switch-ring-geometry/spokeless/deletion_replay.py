"""Replay the hereditary order-13 and order-14 screens."""
from pathlib import Path
import json
import networkx as nx
D=Path(__file__).parent
def read(s):return json.loads((D/s).read_text())
def pack(d,skip=None):
    V=set(range(d['n']))
    if skip is not None:V.remove(skip)
    G=nx.Graph();G.add_nodes_from(V);G.add_edges_from((u,v)for u,v in d['edges']if skip not in (u,v))
    nx.set_node_attributes(G,{u:2 if u==d['center']else int(u in d['anchors'])for u in V},'role')
    return G
def iso(A,B):return nx.is_isomorphic(A,B,node_match=lambda a,b:a['role']==b['role'])
X=read('census-13.json');Y=read('census-14.json');Z=read('switch-no-spoke-12-59.json')
base=pack(Z);R=[pack(d)for d in X];C13=[];C14=[]
for i,d in enumerate(X):
    S=d['tutte_barrier']
    if S:
        assert not set(S)&set(d['anchors'])
        assert iso(pack(d,S[0]),base)
        C13.append([i,S[0]])
for i,d in enumerate(Y):
    S=d['tutte_barrier']
    if S:
        assert not set(S)&set(d['anchors'])
        A=pack(d,S[0]);j='EULER' if A.number_of_edges()>66 else next(j for j,G in enumerate(R)if iso(A,G))
        C14.append([i,S[0],j])
assert len(C13)==18 and len(C14)==339
from collections import Counter
print('verified 18 induced order-12 and 339 induced order-13 certificates',Counter(j for i,z,j in C14))
