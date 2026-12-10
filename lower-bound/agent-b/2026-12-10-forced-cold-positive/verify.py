"""Replay an actual quiet fold and the positive OR2 mounted on its forced nonedge."""
from pathlib import Path
import json,itertools,subprocess,sys
from rotation import e,rotation
B=Path(__file__).resolve().parent
H=B.parent/'2026-12-10-hard-quiet-nonclique'
if not H.exists():H=B.parent/'virtual-authority-hard-quiet-package'
subprocess.run([sys.executable,str(H/'verify.py')],check=True)
O=json.loads((H/'certificate.json').read_bytes())['hard']
D=json.loads((B/'certificate.json').read_bytes())
def G(z):
    P=[set(map(tuple,p))for p in z['pages']]
    assert len(P)==2 and not P[0]&P[1]
    for r,p in zip(z['rot'],P,strict=True):assert len(r)==z['n'];rotation(r,p)
    return P
def K(u):return set(itertools.combinations(sorted(u),2))
for i,Z in enumerate(D):
    A=Z['source'];Q=G(A);E=Q[0]|Q[1];P=G(Z);R=P[0]|P[1];H0=O[i]
    r,t=H0.get('ports',H0.get('flags'))[1]
    U={u:u-(u>t) for u in range(H0['n'])if u!=t};U[t]=U[r]
    assert A['n']==H0['n']-1 and A['fold']==[r,t] and A['forced']==H0['ctrl']
    assert E=={e(U[u],U[v])for p in G(H0)for u,v in p}
    a,b=A['forced'];assert e(a,b) not in E
    assert len(A['word'])==A['n'] and all(0<=c<9 for c in A['word'])
    assert all(A['word'][u]!=A['word'][v]for u,v in E)
    # Same nine-colour input test true would violate the parent NAND:
    # its output is fixed true by the physical fold. Restoring r--w
    # also creates a rank-seven authority joined to an actual edge.
    C=Z['C'];C['rot']=C['rotations'];CP=G(C);CE=CP[0]|CP[1]
    assert C['ports']==[[0,1],[2,3],[4,5]]
    assert CE==K(range(10))-{tuple(f)for f in C['ports']}
    T={int(u):v for u,v in Z['map'].items()}
    assert (T[0],T[1])==(a,b) and len(set(T.values()))==10
    assert set(T.values())&set(range(A['n']))=={a,b}
    assert R==E|{e(T[u],T[v])for u,v in CE}
    assert Z['flags']==[[T[u],T[v]]for u,v in C['ports']]
    # C needs some equality; the first is impossible, not a real edge.
    assert set(map(int,Z['words']))=={2,4,6}
    for m,w in Z['words'].items():
        assert all(0<=c<9 for c in w) and len(w)==Z['n']
        assert all(w[u]!=w[v]for u,v in R)
        assert int(m)==sum((w[u]==w[v])<<j for j,(u,v)in enumerate(Z['flags']))
    print('native exact-nine OR2 with a forced cold nonedge',Z['n'],list(map(len,P)))
assert len(D)==2
