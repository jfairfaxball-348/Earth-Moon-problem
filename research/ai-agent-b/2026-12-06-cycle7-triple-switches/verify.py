"""Portable exact palette coverage for labelled three-edge replacement scopes."""
from collections import Counter
import argparse,gzip,itertools as it,json
from pathlib import Path

n=28
U=set(it.combinations(range(n),2))
E={e for e in U if e[0]//4==e[1]//4 or (e[0]//4-e[1]//4)%7 in (1,6)}
A=sorted(U-E)

def edge(u,v):
    return tuple(sorted((u,v)))

def signatures(D):
    fixed={u for e in D for u in e}
    slot=lambda u:(u//4,u%4 if u in fixed else -1)
    q={}
    for e in sorted(E-set(D)):q.setdefault(tuple(sorted(map(slot,e))),e)
    return q.values()

def all_start_triples():
    return {tuple(sorted((e,f,h))) for e in ((0,1),(0,4)) for f in signatures([e]) for h in signatures([e,f])}

def iso_code(T):
    active=sorted({v for e in T for v in e})
    W=[[u for u in active if u//4==b] for b in range(7)]
    z=None
    for g in it.product(*(it.permutations(range(len(w))) for w in W)):
        p={u:x for r,w in zip(g,W) for x,u in zip(r,w)}
        for s,delta in it.product((1,-1),range(7)):
            R=lambda u:4*((s*(u//4)+delta)%7)+p[u]
            H=tuple(sorted(edge(R(u),R(v)) for u,v in T))
            z=H if z is None else min(z,H)
    return z

def clique_barrier():
    S=[a for a in it.product(range(5),repeat=7) if sum(a)==9]
    costs=[sum(a[i]*a[j] for i in range(7) for j in range(i+1,7) if (i-j)%7 not in (1,6)) for a in S]
    assert min(costs)==4
    return len(S)

def bitsets():
    total=len(A)*(len(A)-1)*(len(A)-2)//6
    P=[bytearray((total+7)//8) for _ in A]
    B=[1<<i for i in range(8)]
    for j,(r,s,t) in enumerate(it.combinations(range(len(A)),3)):
        k=j>>3;m=B[j&7]
        P[r][k]|=m;P[s][k]|=m;P[t][k]|=m
    return total,[int.from_bytes(m,'little') for m in P]

def read(a):
    if a.is_dir():
        return [json.loads(f.read_text()) for f in sorted(a.glob('scope-*.json'))]
    with gzip.open(a,'rt') as f:return json.load(f)

def main():
    p=argparse.ArgumentParser();p.add_argument('evidence',type=Path);p.add_argument('--complete',action='store_true');a=p.parse_args()
    R=read(a.evidence)
    reps=all_start_triples()
    assert len(reps)==645
    universe={iso_code(w) for w in reps}
    seen=set(); encountered=set(); P=bitsets(); total,bits=P; full=(1<<total)-1
    data=Counter()
    for r in R:
        D=tuple(sorted(map(tuple,r['deleted'])));assert D in reps
        code=iso_code(D);assert code not in encountered and code in universe; encountered.add(code)
        data['scopes']+=1
        residue=full
        F=E-set(D)
        for q in r['palettes']:
            assert len(q)==n and all(0<=c<9 for c in q) and all(q[u]!=q[v] for u,v in F)
            if residue:
                loss=0
                for j,(u,v) in enumerate(A):
                    if q[u]==q[v]:loss|=bits[j]
                residue&=loss
                if not residue:seen.add(code)
            data['palettes']+=1
        if residue:
            data['open_triples']+=residue.bit_count()
            data['open_scopes']+=1
    if a.complete:assert seen==universe
    print(dict(data,exact_palette_covered=len(seen),all_deletion_orbits=len(universe),triples_per_scope=total,nine_set_occupancies=clique_barrier()))
if __name__=='__main__':main()
