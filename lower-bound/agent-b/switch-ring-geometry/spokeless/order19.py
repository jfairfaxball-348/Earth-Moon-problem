"""DRAT replay of the final cardinality contradiction, after the degree lemma."""
from pathlib import Path
from pysat.card import CardEnc
from pysat.solvers import Glucose4
D=Path(__file__).parent
# The 16 ordinary old vertices may have degree 8; h_i means that it does.
# The hand-checked degree argument gives sum(h_i)>=8 and <=7.
L=list(range(1,17))
A=CardEnc.atleast(L,8,top_id=16);B=CardEnc.atmost(L,7,top_id=A.nv)
C=A.clauses+B.clauses
(D/'order19.cnf').write_text(f'p cnf {B.nv} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in C))
with Glucose4(bootstrap_with=C,with_proof=True) as S:
    assert S.solve() is False
    P=S.get_proof()
    if not P or P[-1].strip()!='0':P.append('0')
    (D/'order19.drat').write_text('\n'.join(P)+'\n')
