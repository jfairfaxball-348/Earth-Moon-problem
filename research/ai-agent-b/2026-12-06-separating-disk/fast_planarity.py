"""Native Boolean LR test. The final proof auditor still uses NetworkX."""
from ctypes import CDLL,POINTER,c_int
from pathlib import Path
import networkx as nx

try:
    _fn=CDLL(str(Path(__file__).with_name('em-planar-kernel.so'))).em_planar_bool
    _fn.argtypes=[c_int,c_int,POINTER(c_int),c_int,POINTER(c_int)]
    _fn.restype=c_int
except OSError:_fn=None

def check(V,E,witness=False):
    """Return bool or (bool, literal obstruction edges)."""
    Q=list(E)
    if _fn is not None:
        vs=sorted(V);mp={v:i for i,v in enumerate(vs)};n=len(vs);m=len(Q)
        u=(c_int*(2*m))(*(mp[v] for e in Q for v in e))
        out=(c_int*(m+1 if witness else 1))()
        q=_fn(n,m,u,int(witness),out)
        if q>=0:
            if not witness:return bool(q)
            if q:return True,[]
            if 0<out[0]<=m and all(0<=j<m for j in out[1:out[0]+1]):
                return False,[Q[i] for i in out[1:out[0]+1]]
    G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(Q)
    q,b=nx.check_planarity(G,counterexample=witness)
    return (q,[] if q else list(b.edges())) if witness else q
