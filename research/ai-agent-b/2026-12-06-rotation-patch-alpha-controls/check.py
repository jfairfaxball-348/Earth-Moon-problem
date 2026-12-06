"""Independently replay archived graph edits and measure literal independent sets."""
import argparse, collections, gzip, itertools, json
from pathlib import Path
import networkx as nx


def edges(x):
    return {tuple(sorted(e)) for e in x}


def planar(n,Q):
    assert not Q[0]&Q[1]
    for E in Q:
        G=nx.Graph()
        G.add_nodes_from(range(n))
        assert all(0<=u<v<n for u,v in E)
        G.add_edges_from(E)
        assert nx.check_planarity(G)[0]


def apply_chains(P, chains):
    Q=[A.copy() for A in P]
    for j,u,v in chains:Q[j].remove(tuple(u))
    for j,u,v in chains:Q[j].add(tuple(v))
    return Q


def apply_trace(n, P, trace):
    Q=[A.copy() for A in P]
    for op in trace:
        k=op[0]
        if k=='local':
            _,j,e,f=op
            if e is not None:Q[j].remove(tuple(e))
            Q[j].add(tuple(f))
        elif k=='chain':
            Q=apply_chains(Q,op[1])
        elif k=='patch':
            _,j,removed,added=op
            Q[j].difference_update(edges(removed))
            Q[j].update(edges(added))
        elif k=='relabel':
            _,j,u,v=op
            def perm(x):return v if x==u else u if x==v else x
            Q[j]={tuple(sorted((perm(a),perm(b)))) for a,b in Q[j]}-Q[1-j]
        elif k=='coupled-local':
            for _,j,e,f in op[1]:
                if e is not None:Q[j].remove(tuple(e))
                Q[j].add(tuple(f))
        else:raise ValueError(k)
        planar(n,Q)
    return Q


def apply_quotient(n,P,steps):
    Q=[A.copy() for A in P]
    for step in steps:
        if 'identified' in step:
            u,v=step['identified']
            g=[i-int(i>v) for i in range(n)]
            g[v]=u
            assert g==step['map']
            Q=[{tuple(sorted((g[a],g[b]))) for a,b in A if g[a]!=g[b]} for A in Q]
            b=step['overlap_assignment']
            common=sorted(Q[0]&Q[1])
            if b!=2:
                assert b in (0,1)
                Q[b].difference_update(common)
            else:
                for e in common:Q[int(len(Q[1])>len(Q[0]))].remove(e)
            n-=1
        elif 'repair' in step:
            for j,e in step['repair']:Q[j].remove(tuple(e))
            planar(n,Q)
        elif 'added' in step:
            for j,e in step['added']:
                Q[j].add(tuple(e))
            planar(n,Q)
        else:raise ValueError(step.keys())
    return n,Q


def measure(n,Q):
    U=set.union(*Q)
    def free(S):return all(e not in U for e in itertools.combinations(S,2))
    count=sum(free(S) for S in itertools.combinations(range(n),4))
    if n!=27:return count,0,None
    triple=[0]*n
    for T in itertools.combinations(range(n),3):
        if free(T):
            for v in T:triple[v]+=1
    r=min(range(n),key=lambda v:(triple[v],v))
    return count,triple[r],r


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('archive',type=Path)
    a=ap.parse_args()
    data=json.loads(gzip.decompress(a.archive.read_bytes()))
    for lab,rec in sorted(data['controls'].items()):
        n=rec['n']
        Q=[edges(rec[f'edges_part{i}']) for i in (1,2)]
        planar(n,Q)
        c=rec['colouring9']
        assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in set.union(*Q))
        if 'restart_pages' in rec:
            P=list(map(edges,rec['restart_pages']))
            planar(n,P)
            assert apply_trace(n,P,rec['trace'])==Q
        if 'quotient_steps' in rec:
            P=list(map(edges,rec['origin_pages']))
            source_n=n+sum('identified'in step for step in rec['quotient_steps'])
            planar(source_n,P)
            assert apply_quotient(source_n,P,rec['quotient_steps'])==(n,Q)
        if 'chain_root_pages' in rec:
            P=list(map(edges,rec['chain_root_pages']))
            planar(n,P)
            assert apply_chains(P,rec['chain'])==Q
            out=tuple(rec['chain'][0][1]);new=tuple(rec['chain'][-1][2])
            assert set.union(*Q)==(set.union(*P)-{out})|{new}
        if n==68 and 'merit' in rec:
            degrees=collections.Counter(v for e in set.union(*Q) for v in e)
            assert len(degrees)==n and rec['merit']==[sum(map(len,Q)),min(degrees.values()),sum(x>=10 for x in degrees.values())]
        if n in (27,28):
            score,triples,r=measure(n,Q)
            assert rec['independent_four_sets']==score
            if n==27 and ('restart_pages'in rec or 'quotient_steps'in rec):
                assert (rec['anchor'],rec['anchor_independent_triples'])==(r,triples)
            lab+=f' n={n} I4={score} min_anchored_triples={triples}'
        print(lab,'edges',sum(map(len,Q)),'literal proper palette uses',len(set(c)))


if __name__=='__main__':
    main()
