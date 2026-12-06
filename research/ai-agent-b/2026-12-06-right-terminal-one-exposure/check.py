"""Check isolated-colour right palettes and left page paths without solvers."""
import collections,gzip,json,sys
from pathlib import Path
z=json.loads(Path(sys.argv[1]).read_text())
a=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))['root']
B=(7,8);n=a['n'];P=[{tuple(e) for e in a[f'edges_part{j}']} for j in (1,2)]
E=P[0]|P[1];assert len(E)==193 and n==38 and not P[0]&P[1]
H={v:set() for v in range(n) if v not in B}
for u,v in E:
    if u in H and v in H:H[u].add(v);H[v].add(u)
L=[]
while H:
    U={next(iter(H))};Q=list(U)
    for u in Q:
        for v in H[u]-U:U.add(v);Q.append(v)
    for u in U:del H[u]
    L.append(sorted(U|set(B)))
L,R=sorted(L,key=len);assert list(map(len,(L,R)))==[19,21]
q=z['right'];assert q['old_labels']==R
I={u:i for i,u in enumerate(R)};K={(I[u],I[v]) for u,v in E if u in I and v in I}
term=tuple(q['ports']);assert term==tuple(I[u] for u in B) and term not in K and len(K)==98
assert K==set(map(tuple,q['edges']))
O=[{j if i==v else i for i,j in K if v in (i,j)} for v in term]
assert not O[0]&O[1]
seen=set()
for r in q['classes']:
    U=tuple(r['old_colour_class']);C=r['palette']
    assert len(C)==21 and set(C)<=set(range(9)) and all(C[u]!=C[v] for u,v in K)
    assert C[term[0]]==C[term[1]] and U and U not in seen
    seen.add(U);assert U==tuple(i for i,c in enumerate(C) if c==C[U[0]])
assert seen=={term}|{(i,) for i in range(21) if i not in term}
C=q['different8'];assert len(C)==21 and set(C)<=set(range(8)) and all(C[u]!=C[v] for u,v in K)
assert C[term[0]]!=C[term[1]]
sizes=[]
for H,Q in zip(P,z['left_disjoint_paths'],strict=True):
    W=set()
    for X in Q:
        assert len(X)==len(set(X)) and set(X)<=set(L) and (X[0],X[-1])==B
        S={tuple(sorted((u,v))) for u,v in zip(X,X[1:])}
        assert S<=H and not S&W
        W|=S
    sizes.append(len(Q))
assert sizes==[7,4]
print('verified right palettes',len(seen),'left edge-disjoint paths',sizes)
