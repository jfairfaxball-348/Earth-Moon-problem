from pathlib import Path
from itertools import combinations
import base64,gzip,hashlib,json,subprocess,tempfile
import networkx as nx
P=Path(__file__).parent
raw=gzip.decompress(base64.b64decode((P/'colour-words.b64').read_text()))
assert hashlib.sha256(raw).hexdigest()=='12e26f6243830bd3ef77e7519300042d0ea24d8b1385ec90f7c274e047ca4403'
D=json.loads(raw)
pages=json.loads((P/'pages.json').read_text())
N=[33,38,48,49,54,63,72,90,97]
def proper(w,E,n):
    assert len(w)==n and set(w)<=set('012345678') and all(w[u]!=w[v] for u,v in E)
def plan(E): return nx.check_planarity(nx.Graph(E))[0]
def run(exe,E,C,mode):
    rows=[f'101 {len(E)} {mode}',*('%d %d'%e for e in sorted(E)),str(len(C)),*('%d %d'%e for e in sorted(C))]
    lines=subprocess.check_output([str(exe)],input=('\n'.join(rows)+'\n').encode()).decode().splitlines()
    A={tuple(map(int,l.split()[1:])) for l in lines if l.startswith('A ')}
    R={tuple(map(int,l.split()[1:])) for l in lines if l.startswith('R ')}
    assert all(plan(E|{p}) for p in A)
    assert all(plan((E-{(a,b)})|{(u,v)}) for u,v,a,b in R)
    return A,R
def main():
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'geometry'
        subprocess.run(['g++','-O3','-std=c++17',str(P/'geometry.cpp'),'-o',str(exe)],check=True)
        for name,p in pages.items():
            E=[set(map(tuple,q)) for q in p]
            assert list(map(len,E))==([286,281] if name=='A' else [292,293])
            assert not E[0]&E[1] and all(map(plan,E))
            H=E[0]|E[1]; G={e for e in H if e[1]!=100}
            assert {u for u,v in H if v==100}==set(N)
            M=set(combinations(N,2))-G
            assert len(M)==24 and M=={tuple(map(int,p.split(','))) for p in D[name]}
            for p,w in D[name].items():
                u,v=map(int,p.split(',')); proper(w,G,100); assert w[u]==w[v]
            absent=set(combinations(range(101),2))-H
            U=set(); R=set()
            for j,e in enumerate(E):
                a,_=run(exe,e,absent,0); a2,r=run(exe,e,M,1); assert not a2
                assert len(a)==([18,24] if name=='A' else [7,3])[j]
                U|=a; R|={(j,*p) for p in r}
            assert len(U)==(42 if name=='A' else 9) and len(R)==7
            U2=U|{(u,v) for j,u,v,a,b in R}
            assert len(U2)==(48 if name=='A' else 15)
            proper(D['repair' if name=='A' else 'lean'],H|U2,101)
            if name=='A':
                proper(D['augmentation'],H|U,101)
                w=D['repair']; C={e for e in combinations(range(100),2) if e not in H and w[e[0]]==w[e[1]]}
                assert len(C)==594
                F=set()
                for j,e in enumerate(E):
                    a,r=run(exe,e,C,2); assert not a and len(r)==[65,53][j];F|={p[:2] for p in r}
                assert len(F)==71 and len(H|U2|F)==686
                proper(D['conflict'],H|U2|F,101)
            print(name,'PASS: collisions and repair envelopes',flush=True)
if __name__=='__main__': main()
