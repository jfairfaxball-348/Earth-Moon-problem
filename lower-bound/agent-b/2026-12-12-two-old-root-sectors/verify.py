"""Reconstruct the exact nine necessary-sector CNFs from portable path witnesses."""
from itertools import combinations, permutations
from pathlib import Path
from collections import defaultdict
import argparse, gzip, json, subprocess
from kuratowski_replay import edge,kuratowski

DIR=Path(__file__).parent
PARENT=json.loads((DIR/'parent.json').read_text())['graph']
F={tuple(e)for e in PARENT['edges']}
OP={e for e in F if e[1]<12}
FILES=json.loads((DIR/'folds.json').read_text())
DATA=json.loads(gzip.decompress((DIR/'kuratowski.json.gz').read_bytes()))

def K(A):return set(combinations(sorted(A),2))

def degree_F(v,F):return sum(v in e for e in F)

def structural():
    # Exact layout of the old donor and its omitted hubs.
    H=set(range(6));R={6,7,8,9,10}
    rim={(6,8),(6,9),(7,9),(7,10),(8,10)}
    assert OP==K(H)|rim|{edge(a,b)for a in H for b in R}|{(a,11)for a in R|H-{2,3}}
    assert len(OP)==59
    assert {e for e in F-OP if set(e)&set(range(1,11))}=={edge(i,q)for i in (2,3)for q in PARENT['cover_probes']}
    assert all(degree_F(v,rim)==2 for v in R) and len(rim)==5
    assert set(range(11))-{a for a,b in OP if b==11}=={2,3}
    tails=set()
    for q,labels in zip(PARENT['cover_probes'],PARENT['tile_maps'],strict=True):
        assert [(i,q)for i in (2,3)]==sorted(e for e in F if q in e and set(e)&{2,3})
        Z=set(labels)-{labels[7]}
        assert K(Z)-F=={edge(11,q)}
        assert Z&set(range(11))=={0}
        assert 12 in Z
        t=labels[7];tails.add(t)
        assert {edge(t,u)for u in Z-set(PARENT['root_pair'])}<=F
    assert K(tails)<=F and len(tails)==3
    for d in FILES:
        x=d['old_root'];M=dict(d['old_map'])
        assert set(M)==set(range(34)) and {i for i in M if M[i]==M[12]}=={x,12}
        assert len(set(M.values()))==d['n']==33
        G={edge(M[a],M[b])for a,b in F}
        assert set(map(tuple,d['edges']))==G
        assert all(a!=b for a,b in G)
        assert all(d['word10'][a]!=d['word10'][b] for a,b in G)
        assert len({e for e in G if set(e)<={M[u]for u in range(12)}})==(60 if x==2 else 59)
        assert len(G)==(183 if x==2 else 185)

def preserves(m,x,S):
    return {m[0],m[x]}=={0,x} and {m[v]for v in S}==set(S) and {edge(m[a],m[b])for a,b in OP}==OP

def all_sectors():
    # Two components must separate p=11 from both uncovered old hubs 2,3.
    # Include all possible bipartitions of V minus the two genuine shared roots.
    H={0,1,4,5};M={2,3};p=11;R=(6,8,10,7,9)
    states={1:[{11},{2,3},{4,11},{6,11},{6,8,11}],6:[{11},{2,3},{1,11},{8,11}]}
    for x in (1,6):
        roots={0,x};V=set(range(12))-roots
        symms=[]
        for h in permutations(H-{0,x}):
            for m in permutations(M):
                for i in range(5):
                    for sgn in (1,-1):
                        P={v:v for v in range(12)};P.update(zip(sorted(H-{0,x}),h));P.update(zip(sorted(M),m))
                        P.update({u:R[(i+sgn*j)%5]for j,u in enumerate(R)})
                        if P[x]!=x:continue
                        assert preserves(P,x,set())
                        symms.append(P)
        possible=set()
        for k in range(1,10):
            for S in combinations(sorted(V),k):
                A=set(S);B=V-A
                if not ((p in A and M<=B)or(p in B and M<=A)):continue
                if len(A)>len(B):continue
                if any({edge(a,b)for a in I for b in J}<=OP for I in combinations(A,3)for J in combinations(B,3)):continue
                if len(OP&K(A|roots))<3*(len(A)+2)-6:continue
                possible.add(frozenset(A))
        expected={frozenset(g[v]for v in S)for g in symms for S in states[x]}
        assert possible==expected,(x,possible-expected,expected-possible)
        for S in states[x]:
            yield x,S

def master(x,S):
    from pysat.card import CardEnc,EncType
    roots={0,x};old=set(range(12))-roots
    small=set(S)|roots;big=(old-set(S))|roots
    forced=K(small)&OP; required=3*len(small)-6
    assert len(forced)>=required
    cross={f for f in OP if set(f)<=old and len(set(f)&S)==1}
    X={f:i+1 for i,f in enumerate(sorted(OP))}
    v=len(X);C=([[X[f]]for f in forced] if len(forced)==required else [])+[[-X[f]]for f in cross]
    def cap(L,b):
        nonlocal v
        E=CardEnc.atmost(L,b,top_id=v,encoding=EncType.seqcounter);C.extend(E.clauses);v=max(v,E.nv)
    cap(list(X.values()),29);cap([-q for q in X.values()],30)
    if len(forced)>required:cap([-X[f]for f in sorted(forced)],len(forced)-required)
    def order(u,w):
        La=[-q for f,q in X.items()if u in f]
        Lb=[q for f,q in X.items()if w in f]
        L=La+Lb;both={q for q in L if q>0 and -q in L}
        cap([q for q in L if abs(q)not in both],len(Lb)-len(both))
    # Sort degrees of true twins in each role. Their transpositions preserve
    # every previous role and degree ordering.
    for labels in ({0,1,4,5},{2,3}):
        for a in (0,1):
            for b in (0,1):
                G=sorted(u for u in labels if (u in roots)==a and (u in S)==b)
                for q,r in zip(G,G[1:]):
                    P={i:i for i in range(12)};P[q]=r;P[r]=q;assert preserves(P,x,S)
                    order(q,r)
    # The pentagon may be rotated to put a minimum-degree rim vertex at 6
    # if the rim was unrestricted. When 6 is singled out, reflection fixing 6
    # exchanges its two non-neighbours 7,10 and its two neighbours 8,9.
    rim=set(range(6,11))
    if not (rim&(roots|S)):
        for q in range(7,11):order(6,q)
        order(7,10)
    elif len(rim&(roots|S))==1:
        assert rim&(roots|S)=={6};order(7,10)
    for h in (0,1):
        sign=1-2*h
        blocks=([big]+([small]if len(small)>=4 else [])) if h==0 else [set(range(12))]
        for B in blocks:
            Tri={f:[]for f in OP if set(f)<=B}
            for U in combinations(sorted(B),3):
                E=list(combinations(U,2))
                if not set(E)<=OP:continue
                v+=1
                for f in E:
                    C.append([-v,sign*X[f]]);Tri[f].append(v)
            for f,A in Tri.items():
                if len(A)<2:C.append([-sign*X[f]])
                else:
                    for i in range(len(A)):
                        C.append([-sign*X[f]]+A[:i]+A[i+1:])
    if 11 in S:
        base={u for u in big-roots if edge(u,11) in OP}
        inside={u for u in small-{11} if edge(u,11) in OP}
        optional=len(forced)-required
        cycle=[]
        for m in range(optional+1):
            for extra in combinations(sorted(inside),m):
                L=set(extra);leaves=sorted(base|L)
                for P in permutations(leaves[1:]):
                    Q=[leaves[0],*P]
                    if Q[1]>Q[-1]:continue
                    A={edge(a,b)for a,b in zip(Q,Q[1:]+Q[:1])}
                    if not A<=OP:continue
                    v+=1
                    for f in A:C.append([-v,-X[f]])
                    if optional:
                        for u in inside:C.append([-v,(-1 if u in L else 1)*X[edge(u,11)]])
                    cycle.append(v)
        C.append(cycle)
    key=str(x)+'-'+'.'.join(map(str,sorted(S)))
    for h,W in DATA[key]:
        assert h in (0,1)
        E={tuple(e)for e in W}
        assert E<=OP and len(E)==len(W) and kuratowski(E)
        C.append([(2*h-1)*X[f]for f in sorted(E)])
    return key,C,v

def solve(checker,out):
    from pysat.solvers import Glucose4
    structural()
    if checker:out.mkdir(parents=True,exist_ok=True)
    for x,S in all_sectors():
        key,C,v=master(x,S)
        with Glucose4(bootstrap_with=C,with_proof=bool(checker))as z:
            assert z.solve() is False,key
            if checker:
                cnf=out/(key+'.cnf');drat=out/(key+'.drat')
                cnf.write_text(f'p cnf {v} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C))
                seq=z.get_proof()
                if seq[-1].strip()!='0':seq.append('0')
                drat.write_text('\n'.join(seq)+'\n')
                p=subprocess.run([checker,str(cnf),str(drat)],capture_output=True,text=True,check=True,timeout=120)
                assert 's VERIFIED' in p.stdout,key
        print(key,len(DATA[key]),'independent UNSAT'+(' and proof verified'if checker else ''),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--drat-trim');p.add_argument('--out',type=Path,default=DIR/'proof-out')
    a=p.parse_args();solve(a.drat_trim,a.out)
