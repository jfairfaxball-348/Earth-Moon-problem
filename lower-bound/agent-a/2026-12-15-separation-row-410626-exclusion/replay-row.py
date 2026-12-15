"""Reject this exact 24-site rung cut by checking its short pure-RUP trace."""
import argparse,hashlib,json
from pathlib import Path
from model import cnf,read
DIGEST='5df9d71becc90ffde9c4afb9ff902993f1f5ccd55295a9491b75b17b07b7e6b5'

def contradiction(clauses,assumptions):
    assigned=set(assumptions)
    if any(-a in assigned for a in assigned):return True
    while True:
        old=len(assigned)
        for cl in clauses:
            if any(a in assigned for a in cl):continue
            u=[a for a in cl if -a not in assigned]
            if not u:return True
            if len(u)==1:assigned.add(u[0])
        if len(assigned)==old:return False

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('group');p.add_argument('--cnf',type=Path)
    a=p.parse_args()
    root=Path(__file__).resolve().parent
    d=read(a.group);x=json.dumps(sorted(d['edges']),separators=(',',':')).encode()
    assert hashlib.sha256(x).hexdigest()==DIGEST
    R=read(root/'triangle-pin-proofs.json')[0];assert R['mask']==410626
    V,C=cnf(d,R,read(root/'core.json'));assert (V,len(C))==(12564,31731)
    if a.cnf:a.cnf.write_text(f'p cnf {V} {len(C)}\n'+''.join(' '.join(map(str,q))+' 0\n'for q in C))
    trace=[list(map(int,l.split()))for l in (root/'row410626.rup').read_text().splitlines()]
    assert len(trace)==16 and trace[-1]==[0]
    for i,q in enumerate(trace,1):
        assert q[-1]==0 and all(1<=abs(v)<=V for v in q[:-1])
        assert contradiction(C,[-v for v in q[:-1]]), f'not RUP at line {i}'
        C.append(q[:-1])
    print('VERIFIED: mask 410626 has no two-page split with the cross ownership pinned.')
    print('16 pure RUP additions, ending at the empty clause.')
