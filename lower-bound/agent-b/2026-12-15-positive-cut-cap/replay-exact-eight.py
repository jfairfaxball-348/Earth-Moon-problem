"""Verify eight-word witnesses and regenerate/replay seven-colour RUP inputs."""
import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path
from pysat.solvers import Glucose4

root = Path(__file__).resolve().parent
def load(name): return json.loads((root/name).read_text())
a=argparse.ArgumentParser(description=__doc__)
a.add_argument('--emit',type=Path)
args=a.parse_args()
data=load('exact-eight-words.json')
for key,c in data.items():
    n,m=map(int,key.split('/'))
    pre='third-private-fold' if n in (28,38) else 'two-private-folds'
    g=load(f'{pre}-{n}-{m}.json')
    assert g['n']==n and len(g['edges'])==m
    E=set(map(tuple,g['edges']))
    w,K=c['word8'],c['clique']
    assert len(w)==n and set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in E)
    assert len(set(K))==7 and all(tuple(sorted((u,v)))in E for u,v in combinations(K,2))
    x=lambda u,k:1+7*u+k
    C=[[x(u,k)for k in range(7)]for u in range(n)]
    C += [[-x(u,k),-x(v,k)]for u,v in g['edges']for k in range(7)]
    C += [[-x(u,k),-x(u,l)]for u in range(n)for k,l in combinations(range(7),2)]
    C += [[x(u,k)]for k,u in enumerate(K)]
    cnf=f'p cnf {7*n} {len(C)}\n'+''.join(' '.join(map(str,L))+' 0\n'for L in C)
    assert hashlib.sha256(cnf.encode()).hexdigest()==c['cnf_sha256']
    with Glucose4(bootstrap_with=C,with_proof=True)as s:
        assert not s.solve()
        if args.emit:
            base=args.emit/f'exact-8-{n}'
            base.with_suffix('.cnf').write_text(cnf)
            base.with_suffix('.rup').write_text('\n'.join(s.get_proof())+'\n')
    print(f'{n}/{m}: eight-word checked; seven-colour input UNSAT')
