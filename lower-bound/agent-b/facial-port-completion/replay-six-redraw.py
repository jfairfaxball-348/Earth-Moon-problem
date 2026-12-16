"""The two fixed disks fail, even though re-embedding without reassigning owners works."""
import runpy
from itertools import combinations,product
from pathlib import Path
P=Path(__file__).resolve().parent
Y=runpy.run_path(str(P/'replay-native-ports.py'))
A=Y['read']('six-redraw-base');B=Y['read']('six-redraw-complete')
E,faces=Y['check'](A);H,_=Y['check'](B)
U=A['ports'];assert U==B['ports']and len(U)==6
O=[]
for f,Q in zip(A['cycles'],faces):
 assert len(f)==len(set(f)) and set(U)<=set(f) and any(Y['norm'](f)==Y['norm'](q)for q in Q)
 O.append([u for u in f if u in U])
F=set.union(*E);J=set.union(*H);S=set(combinations(U,2));missing=sorted(S-F)
assert len(missing)==7 and J==F|S and all(e<=q for e,q in zip(E,H))
planar=Y['Y']['planar']
for d in product(range(2),repeat=len(missing)):
 C=[[e for e,j in zip(missing,d)if j==i]for i in range(2)]
 assert not all(planar(L,r) for L,r in zip(C,O))
for G in (A,B):
 w=G['word8'];assert len(w)==G['n'] and all(0<=c<8 for c in w)
 assert len({w[u]for u in U})==6 and all(w[u]!=w[v]for u,v in G['edges'])
print('128 fixed-disk choices fail; all seven comparisons drawn globally with old owners fixed.')
print('page sizes',list(map(len,E)),'→',list(map(len,H)))
G=Y['read']('six-redraw-grown-181');R,_=Y['check'](G)
assert G['n']==33 and sum(map(len,R))==181 and J<=set.union(*R)
w=G['word8'];assert len(w)==33 and all(0<=c<8 for c in w) and all(w[u]!=w[v]for u,v in G['edges'])
print('separate dense eight-colour extension',G['n'],sum(map(len,R)),list(map(len,R)))
