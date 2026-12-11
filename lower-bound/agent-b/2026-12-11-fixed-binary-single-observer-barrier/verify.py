"""Check witness classes and all nine finite SAT implications; optional DRUP replay."""
import argparse
import hashlib
import itertools as it
import json
from pathlib import Path
import subprocess
import tempfile
from rotation_replay import verify_pages
from pysat.solvers import Solver

def clauses(n,E):
    f=lambda u,c:1+9*u+c
    C=[[f(u,i) for i in range(9)] for u in range(n)]
    C.extend([-f(u,i),-f(u,j)] for u in range(n) for i,j in it.combinations(range(9),2))
    C.extend([-f(u,i),-f(v,i)] for u,v in sorted(E) for i in range(9))
    return C,f

def check_graph(d,w,E):
    assert len(w)==d['n'] and all(type(c) is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in E)

def build(path):
    data=json.loads(Path(path).read_text());d=data['source'];n=d['n'];E=verify_pages(d)
    x,y=r=tuple(d['reserve']);F=d['frame']
    assert (n,len(E),r)==(48,232,(30,31)) and r in E and F==list(range(31,39))
    assert {tuple(s)for s in it.combinations(F,2)}<=E
    w=d['rank9_before'];check_graph(d,w,E-{r});assert w[x]==w[y]
    for w in (d['word9'],d['named_hue_modes']['5'],d['named_hue_modes']['8']):
        check_graph(d,w,E)
    U=set()
    for w,c in data['words']:
        check_graph(d,w,E)
        assert [w[v]for v in F]==list(range(8)) and w[x]==5
        u=tuple(v for v in range(n)if w[v]==c)
        assert u and u not in U
        U.add(u)
    C,f=clauses(n,E-{r})
    C+=[[-f(x,i),f(y,i)]for i in range(9)]+[[f(v,i)]for i,v in enumerate(F)]
    return n,[(C+[[-f(v,h)for v in u]for u in sorted(U)])for h in range(9)],len(U)

def replay(path,checker=None):
    n,C,k=build(path)
    for h,Q in enumerate(C):
        with Solver(name='minisat22',bootstrap_with=Q)as s:
            assert s.solve()is False
        if checker:
            with tempfile.TemporaryDirectory()as temp:
                root=Path(temp);a=root/'check.cnf';b=root/'check.drup'
                a.write_text(f'p cnf {9*n} {len(Q)}\n'+'\n'.join(' '.join(map(str,z))+' 0'for z in Q)+'\n')
                with Solver(name='glucose4',bootstrap_with=Q,with_proof=True)as s:
                    assert s.solve()is False
                    b.write_text('\n'.join([*(s.get_proof()or []),'0'])+'\n')
                result=subprocess.run([str(Path(checker).resolve()),str(a),str(b),'-U','-t','45','-w'],capture_output=True,text=True,timeout=49)
                assert result.returncode==0 and 's VERIFIED'in result.stdout,(h,result.stdout,result.stderr)
                print('DRUP',h,hashlib.sha256(b.read_bytes()).hexdigest(),flush=True)
        print('Covered protected hue',h,'using',k,'checked whole colour classes',flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--drat-trim');a.add_argument('--certificate',default=Path(__file__).with_name('certificate.json'))
    z=a.parse_args();replay(z.certificate,z.drat_trim)
