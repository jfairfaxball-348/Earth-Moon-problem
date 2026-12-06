"""Regenerate an independent small CNF and check its DRAT refutation."""
import argparse
from itertools import combinations,permutations,product
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
from pysat.solvers import Solver

def ed(u,v):return tuple(sorted((u,v)))
def clique(B):return {ed(u,v) for u,v in combinations(B,2)}

def geometry(n,E,typ,mask):
    H={u for u in range(n) if mask>>u&1}
    A={e for e in E if set(e)<=H}
    if typ=='density':
        assert len(H)>=3 and len(A)>6*len(H)-12
        return
    assert typ in ('face','face1') and 4<=len(H)<n
    d=int(typ=='face1')
    assert len(A)==6*len(H)-12-d
    B=sorted({u for u in H if any(ed(u,v) in E for v in set(range(n))-H)})
    triangle=[(len(w),clique(w)) for k in range(4) for w in combinations(B,k) if clique(w)<=A]
    second=triangle.copy()
    if d:
        second.extend((k,set()) for k in range(min(2,len(B))+1))
        for a,b,c in permutations(B,3):
            F={ed(a,b),ed(b,c)}
            if F<=A:second.append((3,F))
        for a,b,c,f in permutations(B,4):
            F={ed(a,b),ed(b,c),ed(c,f),ed(f,a)}
            if F<=A:second.append((4,F))
    M=max(i+j for i,F in triangle for j,G in second if not F&G)
    assert 6*n-12-len(E)<d+6-M
    return B,M

def formula(z):
    q=z['old'];assert q['n']==21 and q['ports']==[0,1]
    assert q['old_labels']==[7,8,*range(19,38)]
    f=lambda x:max(0,x-1)
    E={ed(f(u),f(v)) for u,v in q['edges']}
    assert len(E)==len(q['edges'])==98 and all(0<=u<v<20 for u,v in E)
    n=20;a,b=20,21
    P=z['palettes'];assert len(P)==len(set(map(tuple,P)))==69
    for c in P:
        assert len(c)==20 and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in E)
    assert all(any(c.count(c[u])==1 for c in P) for u in range(20))
    p=IDPool();F=CNF();W={e:p.id(e) for e in [(i,x) for x in (a,b) for i in range(n)]+[(a,b)]}
    for x in (a,b):
        F.extend(CardEnc.atleast([W[i,x] for i in range(n)]+[W[a,b]],9,vpool=p,encoding=EncType.seqcounter).clauses)
    F.extend(CardEnc.atmost(list(W.values()),22,vpool=p,encoding=EncType.seqcounter).clauses)
    for s in (7,8):
        for S in combinations(range(n),s):
            if not clique(S)<=E:continue
            if s==7:F.append([-W[a,b],*[-W[i,x] for i in S for x in (a,b)]])
            else:
                for x in (a,b):F.append([-W[i,x] for i in S])
    for c in P:
        for i,j in product(range(9),repeat=2):
            F.append([W[u,a] for u in range(n) if c[u]==i]+
                     [W[u,b] for u in range(n) if c[u]==j]+([W[a,b]] if i==j else []))
    for t in z['geometry']:
        G={tuple(e) for e in t['edges']}
        assert E<=G<=E|W.keys()
        typ,mask=t['witness'];geometry(n+2,G,typ,mask)
        for order in (a,b),(b,a):
            T={a:order[0],b:order[1]}
            F.append([-W[ed(T.get(u,u),T.get(v,v))] for u,v in sorted(G-E)])
    return F

def main():
    ap=argparse.ArgumentParser();ap.add_argument('checker',type=Path)
    ap.add_argument('--evidence',type=Path,default=Path(__file__).with_name('evidence.json'))
    ap.add_argument('--save',type=Path);a=ap.parse_args();z=json.loads(a.evidence.read_text())
    assert len(z['geometry'])==6
    F=formula(z)
    with Solver(name='g4',bootstrap_with=F.clauses,with_proof=True) as s:
        assert s.solve() is False
        P=s.get_proof()
    if not P or P[-1].strip()!='0':P.append('0')
    with TemporaryDirectory() as folder:
        d=a.save or Path(folder);d.mkdir(exist_ok=True,parents=True)
        f=d/'closure.cnf';r=d/'closure.drat'
        F.to_file(str(f));r.write_text('\n'.join(P)+'\n')
        c=subprocess.run([str(a.checker.resolve()),str(f),str(r)],capture_output=True,text=True,check=True)
        assert 's VERIFIED' in c.stdout+c.stderr
    print('Verified:',len(F.clauses),'clauses;',len(z['palettes']),'literal palettes;',len(z['geometry']),'checked geometry obstructions')
if __name__=='__main__':main()
