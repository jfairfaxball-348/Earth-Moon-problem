"""Independent replay: private-shore obstruction and actual cross-bank trees."""
import base64,gzip,importlib.util,itertools as it,json
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent
def read(path):
    return json.loads(gzip.decompress(base64.b64decode(path.read_text())))
def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))
def E(z):return {e(*f)for f in z['edges']}
def extras(z):return {e(u,v)for u,v,j in z['extra_true_reserve_spokes']}
def V(z):return [set(x)-set(range(z['skeleton']['n']))for x in z['maps']]
def boundary(H,Q):return {v for u in Q for v in H[u]}-Q

def closure(a,b):
    for z in (a,b):
        U=E(z)-extras(z)
        if 'true_output_seam' in z:U-={e(*z['true_output_seam'])}
        assert len(U)==1933 and z['n']==325 and U<=E(z)
        G=nx.Graph(sorted(U))
        Q=V(z)
        assert len(Q)==5 and all(Qi.isdisjoint(Qj)for Qi,Qj in it.combinations(Q,2))
        assert all(len(Qi)==61 and set(G)-Qi-boundary(G,Qi) and not G.subgraph(boundary(G,Qi)).edges() for Qi in Q)
        assert 6*len(G)-12-len(U)==5
        # Every plane layer separately needs at least three fill edges:
        # with <=2 each independent separator needs a fill crossing its
        # private shore, and one edge crosses at most two of the five.
        print('325/1933 essential core: five independent boundaries and slack 5 < 3+3')

def lift(q,z):
    X=E(q);J=z['quotient_map'];n=z['n'];m=q['n'];assert set(J)==set(range(m))and len(J)==n
    U=[{e(*f)for f in z[f'edges_part{j}']}for j in (1,2)]
    S=[{e(*f)for f in L}for L in z['cross_bank_edges']]
    M=lambda f:e(J[f[0]],J[f[1]])
    B=V(q);bank={v:j for j,Q in enumerate(B)for v in Q}
    assert all(len(L)==4 and L<=W for L,W in zip(S,U,strict=True))
    for L in S:
        T=nx.Graph()
        T.add_nodes_from(range(5))
        for f in L:
            u,v=M(f)
            assert u in bank and v in bank and bank[u]!=bank[v]
            assert J.count(u)==J.count(v)==1
            T.add_edge(bank[u],bank[v])
        assert nx.is_tree(T)
    F={M(f)for L in S for f in L}
    assert len(F)==8 and X.isdisjoint(F)
    assert list(map(len,U))==[1261,1274] and U[0].isdisjoint(U[1])
    assert all({M(f)for f in set.union(*U)-set.union(*S)}==X for _ in (0,))
    C=z['colouring9'];D=q['colouring10']
    for delete,expected in ((set(),2535),(extras(q),2531)):
        H=[{f for f in W if M(f)not in delete}for W in U]
        for W in H:
            G=nx.Graph(sorted(W));G.add_nodes_from(range(n));ok,R=nx.check_planarity(G);assert ok;R.check_structure()
        Q=set.union(*H);T=X|F;T-=delete
        assert len(Q)==sum(map(len,H))==len(T)==expected
        assert {M(f)for f in Q}==T and len(D)==m and set(D)<=set(range(10)) and all(D[u]!=D[v]for u,v in T)
        assert len(C)==n and set(C)<=set(range(9)) and all(C[u]!=C[v]for u,v in Q)
        print(n,list(map(len,H)),expected,'literal proper nine; exact-ten projection, not a witness')

if __name__=='__main__':
    A=P.parent/'2026-12-07-a-smaller-screened-five-bank-target'/'actual-axis-spread-five-banks-325-1937.json.gz.b64'
    B=P.parent/'2026-12-07-keep-both-output-labels-on-a-real-edge-seam'/'exact-true-seam-five-bank-325-1938.json.gz.b64'
    C=P.parent/'2026-12-07-spread-safe-shared-roles-across-physical-wings'
    z=read(C/'actual-axis-spread-five-banks-425-2527.json.gz.b64')
    ref=importlib.util.spec_from_file_location('proved_425',C/'check.py')
    old=importlib.util.module_from_spec(ref);ref.loader.exec_module(old)
    old.inspect(z,read(C/'actual-healed-probe-ready-chain-85-409.json.gz.b64'))
    closure(read(A),read(B))
    lift(z,read(P/'literal-two-spanning-cross-bank-trees.json.gz.b64'))
