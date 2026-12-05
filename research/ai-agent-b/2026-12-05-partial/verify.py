"""Replay literal mandatory-edge and transfer certificates, no package installs."""
import argparse,gzip,itertools,json
from pathlib import Path
def edge(a,b):return tuple(sorted((a,b)))
def cl(E,A):return all(edge(a,b) in E for a,b in itertools.combinations(A,2))
def supports(E,S):
    types={'K9':(8,0,False),'K7J3-root-outside':(7,2,False),'K7J3-root-inside':(6,3,True)}
    a,b,i=types[S['mode']];U=set(S['clique']);V=set(S['companions'])
    assert len(U)==a and len(V)==b and not U&V and cl(E,U)
    assert all(edge(u,v) in E for u,v in itertools.product(U,V))
    return U|V,U|V if i else U
def check(E,w,n):
    t=w['kind']
    if t=='K9':assert len(set(w['vertices']))==9 and cl(E,w['vertices']);return
    if t=='Euler':assert len(E)>6*n-12;return
    if t=='extended_link':
        h=w['link'];a=h['root'];Y,R=supports(E,h['completed_core']);P={int(v):q for v,q in h['exterior'].items()}
        assert a not in Y
        assert P and set(P)=={v for v in R if edge(a,v) not in E}
        for c,q in P.items():
            U,T=supports(E,q)
            assert not U&(Y|{a}) and all(edge(v,a) in E or edge(v,c) in E for v in T)
        return
    assert t=='Paper 13 K9 linking'
    a=w['a'];Y=set(w['Y']);D={int(v):set(q) for v,q in w['merged_cliques'].items()}
    assert a not in Y and len(Y)==8 and cl(E,Y)
    assert D and set(D)=={v for v in Y if edge(a,v) not in E}
    for c,Z in D.items():
        assert not Z&(Y|{a}) and len(Z)==8 and cl(E,Z)
        assert all(edge(a,u) in E or edge(c,u) in E for u in Z)

def main():
    p=argparse.ArgumentParser();p.add_argument('proofs');p.add_argument('--parents',default='..');a=p.parse_args()
    def load(z):return json.loads(gzip.decompress(Path(z).read_bytes()))
    H=[]
    for k in ('2026-12-05-k4','2026-12-05-k33'):H.extend(load(Path(a.parents)/k/'evidence/obstructions.json.gz'))
    A=load(a.proofs);covered=set();roots=set()
    for p in A['direct']:
        i=p['parent'];assert i not in covered
        Q=H[i];n=Q['n'];E={tuple(e) for e in Q['edges']};F=set()
        for u,v,b in p['cuts']:
            e=edge(u,v);assert e in E and len(b)==n and set(b)<=set('012345678')
            assert all(b[x]!=b[y] for x,y in E-{e});F.add(e)
        check(F,p['obstruction'],n)
        covered.add(i);roots.add(i)
    for r in A['aliases']:
        i,j=r['alias'],r['parent'];assert i not in covered and j in roots
        S,T=H[i],H[j];m=r['mapping']
        assert S['n']==T['n']==len(m) and set(m)==set(range(len(m)))
        assert {edge(m[u],m[v]) for u,v in S['edges']}=={tuple(e) for e in T['edges']}
        covered.add(i)
    assert set(A['open'])==set(range(len(H)))-covered
    print(f'VERIFIED: {len(roots)} original proofs and {len(covered)-len(roots)} label transfers; {len(A["open"])} parents remain open')
if __name__=='__main__':main()
