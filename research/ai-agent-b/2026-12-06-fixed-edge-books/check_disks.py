"""Rebuild and externally verify every fixed-face book obstruction formula."""
import argparse,collections,subprocess,tempfile
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Solver
from book_model import model,read
def key(i,r,s,h,P):return (i,r,tuple(s),h,P[0],P[1],P[2],tuple(P[3]))
def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate','profiles','cuts','checker'):p.add_argument(k)
    a=p.parse_args();Z=read(a.atlas);c=read(a.palette)['entries'][0]['palette'];P={w['id']:c for w in Z['rotations']}
    for w in read(a.alternate):P[w['id']]=w['palette']
    Q=read(a.profiles);R=read(a.cuts);X={key(i,r,s,h,q) for i,r,s,h,L in Q for q in L}
    assert len(X)==len(R)==110
    T=collections.Counter();W=set()
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'scope.cnf';g=Path(d)/'scope.drat'
        for i,r,s,h,q,cuts in R:
            x=key(i,r,s,h,q);assert x in X and x not in W;W.add(x)
            M=model(Z,P,i,r,s,h,q)
            for j,t,C in cuts:M.cut(j,t,C,True)
            CNF(from_clauses=M.F).to_file(str(f))
            with Solver(name='g4',bootstrap_with=M.F,with_proof=True) as s:
                assert s.solve() is False
                Z0=s.get_proof() or []
            if not Z0 or Z0[-1].strip()!='0':Z0.append('0')
            g.write_text('\n'.join(Z0)+'\n')
            a0=subprocess.run([a.checker,str(f),str(g)],capture_output=True,text=True,check=True)
            assert 's VERIFIED' in a0.stdout
            T.update(verified=1,literal_cuts=len(cuts),clauses=len(M.F))
    assert W==X
    print(dict(T))
if __name__=='__main__':main()
