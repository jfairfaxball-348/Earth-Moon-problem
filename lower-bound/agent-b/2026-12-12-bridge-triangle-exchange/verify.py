"""Regenerate exact eight-colour proofs and independently check them."""
import argparse,json
from pathlib import Path
from itertools import combinations
from subprocess import run
from rotation_replay import verify_pages,edge
P=Path(__file__).parent
D=json.loads((P/'certificate.json').read_text())
def cnf(n,edges,K,k=8):
    x=lambda u,c:1+k*u+c
    C=[[x(u,c)for c in range(k)]for u in range(n)]
    for u,v in sorted(edges):
        for c in range(k):C.append([-x(u,c),-x(v,c)])
    assert set(combinations(K,2))<=edges
    C.extend([x(u,c)]for c,u in enumerate(K))
    return C
def structural():
    original=set().union(*verify_pages(D['old']))
    for q in D['exchanges']:
        E=set().union(*verify_pages(q));n=q['n'];a=tuple(q['added']);b=tuple(q['removed'])
        assert a not in original and b in original and E==(original-{b}|{a})
        assert n==28 and len(E)==133
        w=q['word9'];assert set(w)==set(range(9)) and len(w)==n and all(w[u]!=w[v]for u,v in E)
        C=E|{(u,n)for u in range(n)}
        assert all(sum(edge(u,z)in C and edge(v,z)in C for z in set(range(n+1))-{u,v})>=2 for u,v in C)
        assert a[0]==12 and edge(a[1],27) in C
        yield q,E
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--drat-trim',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    for i,(q,E) in enumerate(structural()):
        n=q['n'];C=cnf(n,E,q['normalizing_clique']);f=a.out/(str(i)+'.cnf')
        f.write_text(f'p cnf {8*n} {len(C)}\n'+''.join(' '.join(map(str,w))+' 0\n'for w in C))
        from pysat.solvers import Glucose4
        with Glucose4(bootstrap_with=C,with_proof=True)as s:
            assert s.solve() is False
            W=s.get_proof()
            if W[-1].strip()!='0':W.append('0')
        proof=a.out/(str(i)+'.drat')
        proof.write_text('\n'.join(W)+'\n')
        r=run([a.drat_trim,str(f),str(proof)],capture_output=True,text=True,check=True,timeout=120)
        assert 's VERIFIED' in r.stdout
        print(i,q['removed'],q['added'],'native 28/133; independent eight-colour proof verified.')
