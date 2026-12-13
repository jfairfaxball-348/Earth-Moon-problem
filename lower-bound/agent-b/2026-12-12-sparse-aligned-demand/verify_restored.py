"""A dependency-free check: one restored gap on the K11 demand core is impossible."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
from lanes import clauses

p=Path(__file__).with_name('restored_core_proof.json')
d=json.loads(p.read_text())
F={tuple(e):i+1 for i,e in enumerate(sorted(d['edges']))}
assert set(F)==set(combinations(range(11),2))-{(2,3),(4,5),(6,7)}
Q=[]
for C,why in d['cuts']:
    assert tuple(sorted(C))in clauses(F,why)
    Q.append(tuple(C))
base=f'p cnf {len(F)} {len(Q)}\n'+'\n'.join(' '.join(map(str,c))+' 0'for c in Q)+'\n'
assert sha256(base.encode()).hexdigest()==d['hash']
steps=0
def solve(Z):
    global steps
    steps+=1
    while True:
        if any(not c for c in Z):return False
        if not Z:return True
        unit=next((c[0]for c in Z if len(c)==1),None)
        if unit is None:break
        Z=[tuple(v for v in c if v!=-unit)for c in Z if unit not in c]
    a=min(Z,key=len)[0]
    return solve(Z+[(a,)])or solve(Z+[(-a,)] )
assert not solve(Q)
print('K11 minus three disjoint edges: all literal cuts checked; no valid ownership in',steps,'DPLL nodes')
