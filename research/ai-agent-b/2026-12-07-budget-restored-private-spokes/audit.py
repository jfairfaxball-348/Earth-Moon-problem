"""Replay the forced-spoke density contradiction on the published 168-label target."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx

def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def verify(f):
 z=json.loads(gzip.decompress(base64.b64decode(Path(f).read_text())))
 q=z['target'];g=q['root_apex'];h=q['central_hinge'];F=set(map(tuple,q['edges']))
 C={u for f in q['root_donor']for u in f};Y=[{u for f in W for u in f}for W in q['leaf_donors']]
 A=q['groups'];j=next(k for k,L in enumerate(A)if len(L)==2);assert A[j]==[2,15] and C&Y[j]=={h}
 S=C|Y[j]|{g};I={f for f in F if set(f)<=S};assert (len(S),len(I))==(42,239)
 H=set();D=set()
 for k,U in enumerate(Y):
  if k==j:continue
  assert len(U)==21 and not U&(S|D)and len(A[k])==1;x=A[k][0]
  assert x in C and e(g,x) not in F
  assert all((e(g,u)in F) != (e(x,u)in F) for u in U)
  G=nx.Graph(q['leaf_donors'][k]);K=max(nx.find_cliques(G),key=len);assert len(K)==8
  H.add(e(g,x));D|=U
 assert len(H)==6 and not H&I and len(I|H)==245>6*len(S)-12
 print('Verified six private paths required: 245 edges on 42 labels after contraction, cap 240.')
if __name__=='__main__':verify(sys.argv[1])
