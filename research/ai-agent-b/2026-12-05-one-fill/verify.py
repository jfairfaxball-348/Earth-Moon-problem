"""Replay the scoped colouring and biplanarity certificates."""
import argparse,gzip,itertools as it,json
from pathlib import Path
from pysat.solvers import Solver
from face_model import checked

def edge(u,v):return tuple(sorted((u,v)))
def graph(h):
    n=h['n'];L=[tuple(e) for e in h['edges']];E=set(L)
    assert len(L)==len(E) and all(0<=u<v<n for u,v in E)
    return n,E

def ccheck(n,E,C,k):
    assert len(C)==n and all(isinstance(c,int) and 0<=c<k for c in C)
    assert all(C[u]!=C[v] for u,v in E)

def nine_unsat(n,E):
    N=[set() for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    best=[]
    def grow(A,Q):
        nonlocal best
        if len(A)>len(best):best=A
        while len(A)+len(Q)>len(best):
            u=min(Q);Q.remove(u);grow(A+[u],N[u]&Q)
    grow([],set(range(n)))
    def x(u,c):return 9*u+c+1
    with Solver(name='g4') as S:
        for u in range(n):
            Q=[x(u,c) for c in range(9)]
            S.add_clause(Q)
            for a,b in it.combinations(Q,2):S.add_clause([-a,-b])
        for u,v in E:
            for c in range(9):S.add_clause([-x(u,c),-x(v,c)])
        for i,u in enumerate(best[:9]):S.add_clause([x(u,i)])
        assert S.solve() is False

def orbit_counts(n,E,permutations,reps):
    V=list(range(n));W=set(it.combinations(V,2));counts=[]
    for g in permutations:
        assert sorted(g)==V and {edge(g[u],g[v]) for u,v in E}==E
    for a in reps:
        assert a in W
        seen={a};queue=[a]
        for u,v in queue:
            for g in permutations:
                p=edge(g[u],g[v])
                if p not in seen:seen.add(p);queue.append(p)
        assert seen<=W
        W-=seen;counts.append(len(seen))
    assert not W
    return counts

def main():
    p=argparse.ArgumentParser();p.add_argument('evidence')
    p.add_argument('--seconds',type=float,default=25);a=p.parse_args()
    z=json.loads(gzip.decompress(Path(a.evidence).read_bytes()))
    critical={}
    ciphers=0
    for h in z['critical']:
        n,E=graph(h);ccheck(n,E,h['ten_certificate'],10);nine_unsat(n,E)
        R=[tuple(x['removed']) for x in h['single_deletions']]
        assert len(R)==len(E) and set(R)==E
        for x in h['single_deletions']:
            ccheck(n,E-{tuple(x['removed'])},x['colour'],9)
        critical[h['lead']]=(n,E);ciphers+=len(E)
    inputs={h['lead']:graph(h) for h in z['leads']}
    for h in z['core_transfers']:
        n,E=inputs[h['lead']];V=set(range(n))
        while True:
            degree={v:0 for v in V}
            for u,v in E:
                if u in V and v in V:degree[u]+=1;degree[v]+=1
            U={u for u in V if degree[u]>=9}
            if U==V:break
            V=U
        L=h['core_labels_in_lead'];assert set(L)==V and len(L)==len(V)
        M={v:i for i,v in enumerate(L)}
        assert (len(L),{edge(M[u],M[v]) for u,v in E if u in V and v in V})==critical['18-core']
    for h in z['positive_controls']:
        import networkx as nx
        n,E=graph(h);red={tuple(e) for e in h['red']};blue={tuple(e) for e in h['blue_completed']};pin=tuple(h['fill'])
        assert red<=E and len(red)==len(blue)==3*n-6 and blue==(E-red)|{pin} and pin not in E-red
        assert all(nx.check_planarity(nx.Graph(L))[0] for L in (red,blue))
        x,_,M=checked(n,E,pin,a.seconds,known_red=red)
        assert x=='SAT' and M==red
    for h in z['one_fill']:
        n,E=graph(h);assert (n,E)==critical[h['lead']]
        reps=[tuple(e) for e in h['representatives']]
        assert orbit_counts(n,E,h['generators'],reps)==h['orbit_sizes']
        for e in reps:
            x,_,_=checked(n,E,e,a.seconds)
            if x!='UNSAT':raise SystemExit(f'{h["lead"]} fill {e}: {x} (not a certificate)')
        print(f'VERIFIED: {h["lead"]} (n={n}, m={len(E)}), {len(reps)} infeasible fill orbits')
    print(f'VERIFIED: {len(critical)} exact-ten edge-critical graphs and {ciphers} explicit nine-colour deletions; two core transfers')

if __name__=='__main__':main()
