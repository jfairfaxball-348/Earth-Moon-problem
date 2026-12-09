"""Check the two-private-shore obstruction with certified small SAT refutations.

Requires networkx, python-sat and a separately built drat-trim executable.
Use: python verify-private-shores.py /path/to/drat-trim
"""
import base64
from collections import Counter, defaultdict
import gzip
import itertools as I
from pathlib import Path
import subprocess
import sys
import tempfile
import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

D = Path(__file__).resolve().parent
V = range(10)
E = set(I.combinations(V, 2)) - {(0,3),(1,4)}
ID = {e:j+1 for j,e in enumerate(sorted(E))}

def edge(a,b):
    return min(a,b),max(a,b)

def obstruction(F):
    """Check the edge set describes a subdivision of K5 or K3,3."""
    N=defaultdict(set)
    for (a,b) in F:
        assert a<b
        N[a].add(b)
        N[b].add(a)
    while (z:=next((x for x,R in N.items() if len(R)==2),None)) is not None:
        a,b=N.pop(z)
        N[a].remove(z)
        N[b].remove(z)
        assert a not in N[b]
        N[a].add(b)
        N[b].add(a)
    assert all(v in N[u] for v,L in N.items() for u in L)
    if len(N)==5:
        assert all(len(L)==4 for L in N.values())
    else:
        assert len(N)==6
        assert all(len(L)==3 for L in N.values())
        A=N[next(iter(N))]
        B=set(N)-A
        assert all(N[u]==B for u in A) and all(N[v]==A for v in B)

def configurations():
    stats=Counter()
    for case in (0,1):
        for p,q in I.product(range(2),repeat=2):
            for tags in I.combinations_with_replacement(range(4),5):
                F=[{0:0,3:1,4:p},{1:0,4:1,3:q}]
                for v,z in zip(range(5,10),tags):
                    for j in range(2):
                        F[j][v]=z>>j&1
                H=[{(a,b)for a,b in E if a in f and b in f and f[a]!=f[b]}for f in F]
                stats[case,'all']+=1
                if case:
                    if H[0]&H[1]:
                        stats[case,'inconsistent']+=1
                        continue
                    P=H[::-1]
                else:
                    P=[set(),H[0]|H[1]]
                skipped=False
                for Q in P:
                    A=nx.Graph(Q)
                    ok,_=nx.check_planarity(A)
                    if ok:
                        continue
                    ok,ob=nx.check_planarity(A,counterexample=True)
                    assert not ok
                    S={edge(a,b)for a,b in ob.edges()}
                    assert S<=Q
                    obstruction(S)
                    stats[case,'obstruction']+=1
                    skipped=True
                    break
                if not skipped:
                    stats[case,'retained']+=1
                    yield F,P
    assert stats=={(0,'all'):224,(1,'all'):224,(0,'obstruction'):215,(1,'inconsistent'):201,
                   (1,'obstruction'):12,(0,'retained'):9,(1,'retained'):11}

def formula(F,P,records):
    cnf=[]
    top=len(E)
    for j,Q in enumerate(P):
        for e in sorted(Q):
            cnf.append([(1-2*j)*ID[e]])
    for j in (1,-1):
        c=CardEnc.atmost(lits=[j*v for v in ID.values()],bound=24,top_id=top,
                         encoding=EncType.seqcounter)
        cnf.extend(c.clauses)
        top=c.nv
    def forbid(S):
        if S<=E:
            for j in (1,-1):
                cnf.append([j*ID[f] for f in sorted(S)])
    for W in I.combinations(V,5):
        forbid(set(I.combinations(W,2)))
    for W in I.combinations(V,6):
        for U in I.combinations(W[1:],2):
            A={W[0],*U}
            forbid({edge(a,b)for a,b in I.product(A,set(W)-A)})
    # Within a block of anonymous vertices with the same shore tags,
    # sort the incident-page words to the five distinguished vertices.
    tags={u:tuple(f[u]for f in F)for u in range(5,10)}
    for j in range(5,9):
        if tags[j]!=tags[j+1]:
            continue
        equals=[]
        for u in range(5):
            a,b=ID[edge(u,j)],ID[edge(u,j+1)]
            cnf.append([-a,b,*[-h for h in equals]])
            top+=1
            t=top
            cnf.extend([[-a,-b,t],[a,b,t],[-a,b,-t],[a,-b,-t]])
            equals.append(t)
    i=0
    while i<len(records):
        k=records[i]
        m,j=k>>1,k&1
        assert 0<m<=43 and i+1+m<=len(records)
        Q={divmod(h,10)for h in records[i+1:i+1+m]}
        assert Q<=E and len(Q)==m
        obstruction(Q)
        cnf.append([(2*j-1)*ID[c]for c in sorted(Q)])
        i+=1+m
    return top,cnf

def main():
    checker=str(Path(sys.argv[1]).resolve(strict=True))
    data=gzip.decompress(base64.b64decode(''.join(''.join(p.read_text().split())
                          for p in sorted(D.glob('cuts-[0-9]'))),validate=True)).split(b'\xff')
    assert len(data)==20
    with tempfile.TemporaryDirectory() as scratch:
        formula_path=Path(scratch)/'instance.cnf'
        proof_path=Path(scratch)/'proof.drat'
        for i,((F,P),records) in enumerate(zip(configurations(),data,strict=True)):
            n,C=formula(F,P,records)
            formula_path.write_text(f'p cnf {n} {len(C)}\n'+''.join(' '.join(map(str,z))+' 0\n'for z in C))
            with Solver(name='g4',bootstrap_with=C,with_proof=True)as s:
                s.conf_budget(1000000)
                assert s.solve_limited() is False
                proof_path.write_text('\n'.join(s.get_proof())+'\n')
            r=subprocess.run([checker,str(formula_path),str(proof_path)],capture_output=True,text=True,timeout=60)
            assert r.returncode==0 and 's VERIFIED' in r.stdout, r.stdout[-500:]
            print(i,'DRAT verified',flush=True)

if __name__=='__main__':
    main()
