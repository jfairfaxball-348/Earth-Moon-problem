"""Necessary clauses at a two-vertex separator of a near-maximal planar page."""
from itertools import combinations

def clauses(vertices, variables, pinned=(), shore_max=2, boundary_max=14):
    """Yield valid clauses in signed page-ownership literals.

    Hypothesis: the selected edges on vertices form a simple planar graph
    with at least 3*len(vertices)-7 edges. Pinned edges must be selected.
    Optional enumeration limits only omit clauses.
    """
    U=set(vertices)
    assert len(U)>=5
    def edge(a,b):return tuple(sorted((a,b)))
    E=set(variables)
    assert all(e[0]<e[1] and set(e)<=U for e in E)
    assert all(isinstance(v,int) and v for v in variables.values())
    assert len(set(map(abs,variables.values())))==len(E)
    P=list(map(set,pinned))
    assert all(tuple(sorted(e)) in E for e in P)
    adj={u:{v for v in U if edge(u,v) in E}for u in U}
    seen=set()
    for k in range(1,min(shore_max,len(U)-3)+1):
        for side in combinations(sorted(U),k):
            X=set(side)
            must={next(iter(e-X))for e in P if len(e&X)==1}
            if len(must)>2:continue
            for ab in combinations(sorted(U-X),2):
                B=set(ab)
                if not must<=B:continue
                cross=tuple(sorted({variables[edge(u,v)]for u in X for v in adj[u]-X-B}))
                if len(cross)>boundary_max:continue
                W=[variables[e]for e in combinations(sorted(X|B),2)if e!=ab and e in E]
                required=3*len(X)-1
                if ab not in E or len(W)<required:
                    C=[cross]
                else:
                    C=[(variables[ab],*cross)]
                    C.extend((*cross,*z)for z in combinations(W,len(W)-required+1))
                for c in C:
                    c=tuple(sorted(c))
                    if c not in seen:seen.add(c);yield c

def validate_example():
    # Two tetrahedra glued along 0--1: an 11-edge near-triangulation at order 6.
    K=set(combinations(range(6),2))
    E=set(combinations((0,1,2,3),2))|set(combinations((0,1,4,5),2))
    V={e:i+1 for i,e in enumerate(sorted(K))}
    C=list(clauses(range(6),V))
    truth={v:e in E for e,v in V.items()}
    def sat(c):return any(truth[abs(v)]==(v>0)for v in c)
    assert all(map(sat,C))
    truth[V[0,1]]=False
    assert not all(map(sat,C))
    truth[V[2,4]]=True
    assert all(map(sat,C))
    return len(C)
if __name__=='__main__':print('Checked planted separator and boundary controls:',validate_example())
