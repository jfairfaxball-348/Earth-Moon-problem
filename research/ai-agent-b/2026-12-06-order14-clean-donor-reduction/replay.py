"""Kuratowski plus triangular incidence: standalone ordinary-CNF and external proof check."""
import argparse
from collections import defaultdict
import hashlib
import itertools as it
import json
from pathlib import Path
import subprocess
import tempfile

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from verify import build

def edge(u, v):
    return (u, v) if u < v else (v, u)

def kuratowski(W):
    A = defaultdict(set)
    for x, y in W:
        assert y not in A[x]
        A[x].add(y)
        A[y].add(x)
    while True:
        u = next((u for u,b in A.items() if len(b)==2), None)
        if u is None:
            break
        x,y=sorted(A.pop(u))
        A[x].remove(u); A[y].remove(u)
        assert y not in A[x]
        A[x].add(y); A[y].add(x)
    V=set(A)
    if len(A)==5 and all(A[x]==V-{x} for x in A):
        return
    assert len(A)==6
    a=min(A)
    P=set(A[a]); Q=V-P
    assert len(P)==len(Q)==3 and all(A[x]==Q for x in P) and all(A[y]==P for y in Q)

def formula(n,E,cuts):
    Z=sorted(E)
    I={e:j for j,e in enumerate(Z,1)}
    top=len(Z); F=defaultdict(list); C=[[I[Z[0]]]]
    def fresh():
        nonlocal top
        top+=1
        return top
    def card(L,b,low=False,cond=None):
        nonlocal top
        if low and b>len(L) or not low and b<0:
            C.append([-cond] if cond else [])
            return
        if low and b<=0 or not low and b>=len(L):
            return
        B=(CardEnc.atleast if low else CardEnc.atmost)(L,b,top_id=top,encoding=EncType.seqcounter)
        top=max(top,B.nv)
        C.extend(B.clauses if cond is None else [[-cond,*A] for A in B.clauses])
    assert len(Z)==2*(3*n-6)
    for page in (0,1):
        s=1-2*page
        card([s*I[e] for e in Z],3*n-6)
        for B in it.combinations(range(n),3):
            P=list(it.combinations(B,2))
            if not all(e in E for e in P):
                continue
            x=fresh()
            for e in P:
                F[page,e].append(x)
                C.append([-x,s*I[e]])
        for e in Z:
            L=F[page,e]
            card(L,2)
            card(L,2,True,s*I[e])
        for v in range(n):
            card([s*I[e] for e in Z if v in e],3,True)
    count=0
    for a,b in it.combinations(range(n),2):
        p=list(range(n)); p[a],p[b]=p[b],p[a]
        T=[edge(p[u],p[v]) for u,v in Z]
        if set(T)!=E:
            continue
        W=[(I[e],I[f]) for e,f in zip(Z,T) if e!=f]
        if not W:
            continue
        count+=1
        prev=fresh(); C.append([prev])
        for x,y in W:
            C.append([-prev,x,-y]); q=fresh()
            C.extend([[-q,prev],[-q,-x,y],[-q,x,-y],[-prev,x,y,q],[-prev,-x,-y,q]])
            prev=q
    for p,W in cuts:
        S=set(map(tuple,W))
        assert p in (0,1) and len(S)==len(W) and S<=E
        kuratowski(S)
        C.append([(2*p-1)*I[e] for e in sorted(S)])
    return top,C,count

def solve_tile(d,src,a):
    E=build(d);S=json.loads((src/f'split-{d}.json').read_text())
    assert S['n']==15 and S['split']==d and set(map(tuple,S['edges']))==E
    k,C,count=formula(15,E,S['cuts'])
    f=a.out/f'split-{d}.cnf'; q=a.out/f'split-{d}.drat'
    f.write_text(f'p cnf {k} {len(C)}\n'+''.join(' '.join(map(str,A))+' 0\n' for A in C))
    with Solver(name='g4',bootstrap_with=C,with_proof=True) as s:
        assert s.solve() is False
        Z=s.get_proof()
    if not Z or Z[-1].strip()!='0':
        Z.append('0')
    q.write_text('\n'.join(Z)+'\n')
    x=subprocess.run([a.drat,str(f),str(q)],capture_output=True,text=True,timeout=180)
    assert x.returncode==0 and 's VERIFIED' in x.stdout,x.stdout+x.stderr
    print(f'tile {d}: {k} vars, {len(C)} clauses, {count} true transpositions, '
          f'{len(S["cuts"])} literal exclusions, sha256 {hashlib.sha256(f.read_bytes()).hexdigest()}: VERIFIED')

def main():
    p=argparse.ArgumentParser(); p.add_argument('--drat',required=True); p.add_argument('--out',type=Path)
    a=p.parse_args()
    src=Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as t:
        a.out=a.out or Path(t)
        a.out.mkdir(parents=True,exist_ok=True)
        for d in (1,2):
            solve_tile(d,src,a)
if __name__=='__main__':
    main()
