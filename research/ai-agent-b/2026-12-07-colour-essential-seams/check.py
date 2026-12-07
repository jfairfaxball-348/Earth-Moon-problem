"""Check the minimum colour-relevant copy equalities and replay real one-label reductions."""
import itertools as it
import json
import runpy
from pathlib import Path
p=Path(__file__).resolve().parent
base=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[base[k]for k in ('uv','edges','rotation','colour')]
manifest={
 (45,38):('2026-12-07-steered-spare-conflicts','actual-endpoint-steered-38.json'),
 (40,33):('2026-12-07-crown-shared-apex','actual-threshold-anchored-33.json'),
}
for f in sorted(p.glob('actual-minimum-core-*.json')):
    z=json.loads(f.read_text());q=z['target'];n,N=z['n'],q['n'];orig=q['original_n']
    b,g=manifest[orig,N];runpy.run_path(str(p.parent/b/'check.py'))
    a=json.loads((p.parent/b/g).read_text());C=a['quotient_map'];assert a['n']==orig
    A=[edges(a[f'edges_part{i}'],orig)for i in (1,2)];E=A[0]|A[1]
    G=[(u,v)for u,v in it.combinations(range(orig),2)if C[u]==C[v]]
    assert len(G)==q['allowed_pair_count']
    L=[tuple(e)for e in q['seam_core']];d=q['core_pair_count']
    assert set(L)<=set(G) and len(L)==len(set(L))==d
    cuts=[]
    for c in q['hitting_words']:
        colour(c,orig,9,E)
        cuts.append({e for e in G if c[e[0]]!=c[e[1]]})
    assert all(cuts)
    # Every smaller set has a particular real proper-nine colouring
    # whose equalities it respects. A size-(d-1) check suffices.
    assert all(any(A.isdisjoint(F)for F in cuts)for A in map(set,it.combinations(G,d-1)))
    C0=list(range(orig))
    def root(x):
        while C0[x]!=x:x=C0[x]
        return x
    for u,v in L:C0[root(v)]=root(u)
    K=[root(x)for x in range(orig)];J={u:i for i,u in enumerate(sorted(set(K)))};M=[J[u]for u in K]
    assert set(M)==set(range(N))
    assert all((M[u]==M[v])==(C[u]==C[v])for u,v in it.combinations(range(orig),2))
    # These sufficient identifications have exactly the known exact-ten
    # quotient. Original exact lower proofs were re-run above.
    F=edges(q['edges'],N)
    assert {edge(M[u],M[v])for u,v in E}==F;colour(q['colouring10'],N,10,F)
    P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]and n<orig
    for W in P:rotation(n,W)
    M=z['quotient_map'];Q=P[0]|P[1]
    assert set(M)==set(range(N)) and len(M)==n and {edge(M[u],M[v])for u,v in Q}==F and len(Q)==len(F)
    colour(z['colouring9'],n,9,Q)
    print('Verified',d,'minimum equalities:',orig,'→',n,'physical',list(map(len,P)),'→',N,len(F),'exact ten')
