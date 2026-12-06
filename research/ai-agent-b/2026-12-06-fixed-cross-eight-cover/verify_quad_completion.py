"""Independently verify complete proper-nine coverage of a fixed pair of planar quadrangulations."""
import argparse,collections,itertools as it,json
from pathlib import Path
from verify_quad_bank_artifacts import rotation,edge

def check(q):
    n=q['n'];assert n==28
    V=list(range(n));F=[q['faces1'],q['faces2']]
    P=[set(map(tuple,q[k])) for k in ('edges_part1','edges_part2')]
    assert not P[0]&P[1] and all(P[j]==rotation(F[j],V) and len(P[j])==52 for j in (0,1))
    E=P[0]|P[1];P0=[];groups=collections.defaultdict(list);incidence=collections.defaultdict(list)
    for j in (0,1):
       for i,f in enumerate(F[j]):
          for e in (edge(f[0],f[2]),edge(f[1],f[3])):
              if e in E:continue
              P0.append(e);groups[j,i].append(len(P0));incidence[e].append(len(P0))
    assert len(P0)==q['slots']
    R=[(-u,-v) for L in (*groups.values(),*incidence.values()) for u,v in it.combinations(L,2)]
    lower=q.get('minimum_bank_chords',0)
    if lower:
       B=[e for e in it.combinations(V,2) if e[0]//4==e[1]//4]
       assert 39<=lower<=42
       R.extend(tuple(x for e in Z for x in incidence[e]) for Z in it.combinations(B,len(B)-lower+1))

    k=q.get('palette_size',9)
    for p in q['palettes']:
       assert len(p)==n and all(type(c)==int and 0<=c<k for c in p)
       assert all(p[u]!=p[v] for u,v in E)
       R.append(tuple(j for j,(u,v) in enumerate(P0,1) if p[u]==p[v]))
    return R

def solve(R):
    calls=0
    def step(F,l):
        return tuple(tuple(x for x in A if x!=-l) for A in F if l not in A)
    def sat(F):
        nonlocal calls
        calls+=1
        while F:
            A=min(F,key=len)
            if not A:return False
            if len(A)>1:break
            F=step(F,A[0])
        if not F:return True
        x=A[0]
        return sat(step(F,x)) or sat(step(F,-x))
    return sat(tuple(R)),calls

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('file',nargs='+',type=Path);a=p.parse_args()
 for f in a.file:
    q=json.loads(f.read_text());C=check(q);z,n=solve(C)
    print(f.name,q['slots'],len(q['palettes']),len(C),n,'open' if z else f'all-fillings-{q.get("palette_size",9)}-colourable')
    assert q['state']!='closed' or not z
