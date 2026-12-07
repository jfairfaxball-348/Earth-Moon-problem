"""Replay the native six-vertex port patches and the two right-bank independence facts."""
import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def read(name,f):
    return json.loads(gzip.decompress(base64.b64decode((P.parent/name/f).read_text())))
def e(a,b):return tuple(sorted((a,b)))
small=read('2026-12-07-mount-both-paired-fans-on-a-sparse-six-hue-Hajos-bank','quiet-six-hue-right-atlases.json.gz.b64')[0]
large=read('2026-12-07-build-a-K5-free-six-colour-right-bank','K5-free-native-palette.json.gz.b64')['right']
assert small['n']==11 and len(small['edges'])==29 and large['n']==13
A=nx.Graph(small['edges']);B=nx.Graph(large['edges'])
assert max(map(len,nx.find_cliques(nx.complement(A))))==2
assert not any(B.has_edge(u,v)for u,v in it.combinations(range(5,10),2))
p=[0,1,2,3];same={(0,1),(2,3)};F=[]
for j in (0,1):
    cross={e(i,2+(i^j))for i in (0,1)};F.append(cross)
    E=same|cross|{e(v,w)for v,w in it.product(p,(4,5))}
    assert len(E)==12
    yes,R=nx.check_planarity(nx.Graph(E));assert yes;R.check_structure()
    assert nx.is_isomorphic(nx.Graph(E),nx.octahedral_graph())
assert F[0].isdisjoint(F[1]) and len(same|set.union(*F))==6
print('two 12-edge virtual planar patches; available independent clones on the 13-label bank')
