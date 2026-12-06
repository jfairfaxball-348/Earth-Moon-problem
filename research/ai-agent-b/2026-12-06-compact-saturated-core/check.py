"""Build an independent necessary triangulation formula and replay its DRAT proof."""
import argparse,itertools,json,subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
from pysat.solvers import Solver
def ed(u,v):return tuple(sorted((u,v)))
def make():
    V=range(12);pairs=list(itertools.combinations(V,2))
    E={(u,v) for u,v in pairs if (u<5<=v) or (v<5 and v-u in (1,4)) or (u>=5 and (u,v)!=(10,11))}
    assert len(E)==60
    p=IDPool();F=CNF()
    X={e:p.id(('red',e)) for e in sorted(E)}
    def card(L,k,eq=False,gate=None):
        if k>len(L):
            if not eq:return
            H=[[]]
        else:
            H=(CardEnc.equals if eq else CardEnc.atmost)(L,bound=k,vpool=p,encoding=EncType.seqcounter).clauses
        F.extend(H if gate is None else [[-gate,*C] for C in H])
    card(list(X.values()),30,True)
    F.append([-min(X.values())])
    adj={u:{v for v in V if ed(u,v) in E} for u in V}
    triples=[S for S in itertools.combinations(V,3) if set(itertools.combinations(S,2))<=E]
    for j,sign in enumerate((1,-1)):
        A={S:p.id(('face',j,S)) for S in triples}
        for S,y in A.items():
            for e in itertools.combinations(S,2):F.append([-y,sign*X[e]])
        for e in sorted(E):card([A[S] for S in triples if set(e)<=set(S)],2,True,sign*X[e])
        for u in V:card([-sign*X[ed(u,v)] for v in sorted(adj[u])],len(adj[u])-3)
        for k in (4,5):
            for S in itertools.combinations(V,k):
                L=list(itertools.combinations(S,2))
                if not set(L)<=E:continue
                if k==4:F.append([-A[T] for T in itertools.combinations(S,3)])
                else:F.append([-sign*X[e] for e in L])
        for S in itertools.combinations(V,3):
            Y=sorted(set.intersection(*(adj[u] for u in S)))
            if len(Y)<3:continue
            L=[]
            for v in Y:
                z=p.id(('cross',j,S,v));L.append(z)
                F.append([z,*[-sign*X[ed(u,v)] for u in S]])
            card(L,2)
    P=[]
    for a,b in ((5,6),(6,7),(7,8),(8,9),(10,11)):P.append({a:b,b:a})
    P.extend(({u:(u+1)%5 for u in range(5)},{u:(-u)%5 for u in range(5)}))
    for j,g in enumerate(P):
        assert {ed(g.get(u,u),g.get(v,v)) for u,v in E}==E
        prev=None
        for e,x in X.items():
            y=X[ed(*(g.get(u,u) for u in e))]
            if x==y:continue
            h=p.id(('prefix',j,e))
            F.append(([-prev] if prev else [])+[-x,y])
            F.extend([[-h,-x,y],[-h,x,-y]])
            if prev:
                F.extend([[-h,prev],[-prev,-x,-y,h],[-prev,x,y,h]])
            else:F.extend([[-x,-y,h],[x,y,h]])
            prev=h
    return F
def main():
    p=argparse.ArgumentParser();p.add_argument('checker',type=Path);p.add_argument('--save',type=Path);a=p.parse_args()
    F=make()
    with Solver(name='g4',bootstrap_with=F.clauses,with_proof=True) as s:
        assert s.solve() is False
        P=s.get_proof()
    if not P or P[-1].strip()!='0':P.append('0')
    with TemporaryDirectory() as tmp:
        q=a.save or Path(tmp);q.mkdir(exist_ok=True,parents=True)
        f=q/'split.cnf';r=q/'split.drat';F.to_file(str(f));r.write_text('\n'.join(P)+'\n')
        z=subprocess.run([str(a.checker.resolve()),str(f),str(r)],capture_output=True,text=True,check=True)
        assert 's VERIFIED' in z.stdout
    print('Verified no split:',len(F.clauses),'clauses.')
if __name__=='__main__':main()
