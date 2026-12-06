"""Portable independent spherical rotation and within-face placement verifier."""
import argparse,json
from pathlib import Path

def edge(u,v):return (u,v) if u<v else (v,u)
def rotation(F,V):
    # Read cyclic neighbour orders directly from consistently oriented face lists.
    occ=set();R={u:{} for u in V}
    for f in F:
        assert len(f)==4 and len(set(f))==4 and all(v in R for v in f)
        for j,v in enumerate(f):
           p=f[(j-1)%4];q=f[(j+1)%4]
           assert (v,q) not in occ and p not in R[v]
           occ.add((v,q));R[v][p]=q
    assert all((v,u) in occ for u,v in occ)
    E={edge(u,v) for u,v in occ}
    for v,P in R.items():
        assert P and set(P)==set(P.values())
        j=min(P);seen=set()
        while j not in seen:
           seen.add(j);j=P[j]
        assert len(seen)==len(P)
    wait=[V[0]];S=set(wait)
    for u in wait:
        for v in R[u]:
            if v not in S:
                S.add(v);wait.append(v)
    assert S==set(V) and len(V)-len(E)+len(F)==2
    return E

def diag_placement(F,E):
    A={}
    for j,f in enumerate(F):
       for x in [edge(f[0],f[2]),edge(f[1],f[3])]:
          A.setdefault(x,[]).append(j)
    M={}
    def find(e,Z):
       for y in A.get(e,()):
          if y in Z:continue
          Z.add(y)
          if y not in M or find(M[y],Z):
             M[y]=e;return True
       return False
    assert all(find(e,set()) for e in sorted(E))
    return M

def verify(q):
    n=q['n'];V=list(range(n))
    P,Q=[set(map(tuple,q[k])) for k in ('edges_part1','edges_part2')]
    assert not P&Q
    if 'quad_faces1' in q:
        F,G=q['quad_faces1'],q['quad_faces2']
    else:F,G=q['faces1'],q['faces2']
    C,D=rotation(F,V),rotation(G,V)
    assert len(C)==len(D)==2*n-4
    weights=q.get('weights',[4]*7); B=[i for i,w in enumerate(weights) for _ in range(w)]
    assert len(B)==n and all((B[u]-B[v])%len(weights) in (1,len(weights)-1) for u,v in C|D)
    assert len(C)==len(D)==2*n-4 and C|D <= { (u,v) for u in range(n) for v in range(u+1,n) if (B[u]-B[v])%len(weights) in (1,len(weights)-1)}
    if 'original_bank_edges' in q:
        assert sum(B[u]==B[v] for u,v in P|Q)==q['original_bank_edges']
        assert sum((B[u]-B[v])%len(weights) in (1,len(weights)-1) for u,v in P|Q)==q['cross_retained']

    a,b=diag_placement(F,P-C),diag_placement(G,Q-D)
    if 'colouring' in q:
        f=q['colouring'];assert len(f)==n and all(f[u]!=f[v] for u,v in P|Q)
    print(dict(n=n,cross_union=len(C|D),overlap=len(C&D),pages=[len(P),len(Q)],diagonals=[len(a),len(b)]))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',nargs='+',type=Path);a=p.parse_args()
    for f in a.file:verify(json.loads(f.read_text()))
