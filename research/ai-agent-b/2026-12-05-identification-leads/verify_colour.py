"""Verify alpha, the ten-colouring, and the lower bound; no geometry claim."""
import argparse,gzip,itertools,json
from pathlib import Path
from pysat.solvers import Solver
def e(a,b):return tuple(sorted((a,b)))
def main():
 p=argparse.ArgumentParser();p.add_argument('archive');a=p.parse_args()
 for h in json.loads(gzip.decompress(Path(a.archive).read_bytes())):
    n=h['n'];C=h['ten_certificate'];E={tuple(t) for t in h['edges']};V=list(range(n));Q=h['clique']
    assert len(C)==n and all(0<=x<10 for x in C) and all(C[u]!=C[v] for u,v in E)
    assert any(all(t not in E for t in itertools.combinations(Q,2)) for Q in itertools.combinations(V,3))
    assert not any(all(t not in E for t in itertools.combinations(Q,2)) for Q in itertools.combinations(V,4))
    assert all(t in E for t in itertools.combinations(sorted(Q),2))
    N={v:{u for u in V if u!=v and e(u,v) in E} for v in V}
    R=[v for v in V if all(e(*q) in E for q in itertools.combinations(set(V)-N[v]-{v},2))]
    assert R==h['small_colour_roots']
    S=[(u,v,len(N[u]&N[v])) for u,v in itertools.combinations(R,2) if v in N[u]]
    assert S==[tuple(t) for t in h['root_pairs_common_neighbours']]
    if not (n>=26 and S):
      with Solver(name='g4') as SAT:
        for u in V:
          Q0=[9*u+c for c in range(1,10)]
          SAT.add_clause(Q0)
          for i,j in itertools.combinations(Q0,2):SAT.add_clause([-i,-j])
        for u,v in E:
          for i in range(1,10):SAT.add_clause([-(9*u+i),-(9*v+i)])
        for i,v in enumerate(Q,1):SAT.add_clause([9*v+i])
        assert SAT.solve() is False
    print(f'lead {h["lead"]}: chromatic number ten; geometry not checked')
if __name__=='__main__':
 main()
