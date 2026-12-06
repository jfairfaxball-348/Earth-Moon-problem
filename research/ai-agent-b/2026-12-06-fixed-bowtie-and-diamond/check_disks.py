"""Independently rebuild all fixed drawing wheel models and verify DRAT."""
import argparse,collections,itertools,subprocess,tempfile
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Solver
from bowtie_model import model,read

def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate','targets','cuts','checker'):p.add_argument(k)
    a=p.parse_args();Z=read(a.atlas);c=read(a.palette)['entries'][0]['palette'];P={d['id']:c for d in Z['rotations']}
    for z in read(a.alternate):P[z['id']]=z['palette']
    D=read(a.targets);R=read(a.cuts);S={(i,tuple(w),d,f) for i,A in D['rows'] for w,s,*q in A if s=='compatible' for d,f,_ in q[0]}
    assert len(S)==len(R)==1137
    V=set();K=collections.Counter()
    with tempfile.TemporaryDirectory() as folder:
        u=Path(folder)/'replay.cnf';v=Path(folder)/'replay.drat'
        for i,w,d,f,cuts in R:
            key=(i,tuple(w),d,f);assert key in S and key not in V;V.add(key)
            M=model(Z,P,i,w,d,f)
            for j,g,l in cuts:M.cut(j,g,l,True)
            CNF(from_clauses=M.F).to_file(str(u))
            with Solver(name='g4',bootstrap_with=M.F,with_proof=True) as solver:
                assert not solver.solve()
                drat=solver.get_proof() or []
            if not drat or drat[-1].strip()!='0':drat.append('0')
            v.write_text('\n'.join(drat)+'\n')
            q=subprocess.run([a.checker,str(u),str(v)],capture_output=True,text=True,check=True)
            assert 's VERIFIED' in q.stdout
            K.update(verified=1,cuts=len(cuts),clauses=len(M.F))
            if len(V)%50==0:print(dict(K),flush=True)
    assert V==S
    print('final',dict(K))
if __name__=='__main__':main()
