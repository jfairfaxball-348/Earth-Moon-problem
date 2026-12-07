"""Independent native and chromatic replay for the hybrid donor."""
import base64
import gzip
import importlib.util
import itertools as it
import json
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent
prior=P.parent/'2026-12-07-build-k8-free-ore-cones'
spec=importlib.util.spec_from_file_location('published_ore_proof',prior/'audit.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
e=mod.e
def rows(n,P):
    P=[{tuple(f)for f in R}for R in P]
    mod.plane(P,n)
    assert all(0<=u<v<n for Q in P for u,v in Q)
    return P

def replay(z,original):
    base,n=mod.network(original)
    # The seed is the join of K3 with the displayed 6-Ore graph.
    # In any 5-word the deleted K6 edge forces equality, so the
    # endpoints' two arms exclude every hue of the other K5.
    r=rows(n,z['root_pages'])
    assert n==27 and set.union(*r)==set.union(*base) and len(set.union(*r))==129
    A=set.union(*r);old_n=n
    for i,t in enumerate(z['steps']):
        f=tuple(t['removed']);g=tuple(t['new_bridge']);x,y=t['new_deleted_local'];J=t['image'];h=t['active_phase']
        assert f in A and len(J)==len(set(J))==9 and J[x] in f
        assert set(J)=={J[x]}|set(range(n,n+8))
        v=next(q for q in f if q!=J[x])
        assert g==e(v,J[y])
        if i==0:
            assert f in r[h]
            S=nx.Graph(sorted(r[h]-{f}));S.add_nodes_from(f)
            assert not nx.has_path(S,*f)
        else:
            assert f==tuple(z['steps'][i-1]['new_bridge'])
        # This is exactly a Hajós join with K9, which preserves
        # the nine-colour lower bound proved for the first body.
        A=(A-{f})|(mod.clique(J)-{e(J[x],J[y])})|{g}
        n+=8
    W=rows(n,[z['edges_part1'],z['edges_part2']]);assert set.union(*W)==A
    assert n==z['n']==43 and len(A)==199
    mod.color(z['colouring9'],9,n,A)
    G=nx.Graph(sorted(A));G.add_nodes_from(range(n))
    K={frozenset(S)for S in nx.find_cliques(G)if len(S)==8}
    assert max(map(len,nx.find_cliques(G)))==8 and K=={frozenset(X)for X in z['k8_cliques']}
    U=set(z['k8free_output_region'])
    assert U<set(range(old_n)) and not any(X&U for X in K)
    assert set().union(*map(set,z['wing_private_labels']))==set(range(old_n,n))
    print(n,len(A),'exact nine and native',list(map(len,W)),'no K8 at any listed output label')
    return A


if __name__=='__main__':
    z=json.loads((P/'native-hybrid-43-199.json').read_text())
    o=json.loads(gzip.decompress(base64.b64decode((prior/'literal-no-K8-27-129.json.gz.b64').read_text())))
    replay(z,o)
