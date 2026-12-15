"""Emit the dense-page necessary conditions for a selected cut row, in Z3 SMT-LIB."""
import argparse
import sys
from shortfaces import build,plain_input

def emit(m,out):
    def line(s):print(s,file=out)
    def lit(i):return f'x{abs(i)}' if i>0 else f'(not x{-i})'
    def many(L):return ' '.join(map(lit,L))
    line('(set-logic QF_FD)')
    for i in range(1,len(m['edges'])+len(m['faces'])+1):line(f'(declare-const x{i} Bool)')
    for C in m['clauses']:line(f'(assert (or {many(C)}))')
    for L,k in m['cards']:
        if len(L)>k:line(f'(assert ((_ at-most {k}) {many(L)}))')
    line('(check-sat)')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('group')
    p.add_argument('mask',type=int)
    p.add_argument('page0_cap',type=int)
    a=p.parse_args()
    n,E=plain_input(a.group)
    assert n==24 and len(E)==126 and 60<=a.page0_cap<=63
    assert not(a.mask>>7&1) and sum(a.mask>>u&1 for u in (6,14,21))==1
    pins={e for e in E if 7 not in e and (a.mask>>e[0]^a.mask>>e[1])&1}
    S={u for u in range(n) if a.mask>>u&1}|{7};T=(set(range(n))-S)|{7}
    high=lambda U:min(3*len(U)-6 if len(U)>=3 else len(U)*(len(U)-1)//2,sum(x in U and y in U for x,y in E))
    assert a.page0_cap>=high(S)+high(T)
    emit(build(n,E,pins,a.page0_cap),sys.stdout)
