from itertools import combinations, product
from pathlib import Path
import json

d=json.loads(Path(__file__).with_name('target.json').read_text())
K=lambda X:set(combinations(sorted(X),2))
e=lambda a,b:tuple(sorted((a,b)))
J=lambda X,Y:{e(a,b) for a,b in product(X,Y)}
C=lambda W:{e(a,b) for a,b in zip(W,W[1:]+W[:1])}
p,u,v,z=11,0,6,12
U=set(range(11))
R=set(range(12,18))
T=R-{z}|{u}
W=[z,18,19,20,21]
H=set(range(6))
M=[6,7,8,9,10]
F=set(map(tuple,d['edges']))
assert d['n']==22 and len(F)==119 and set(W)==set(d['rim']) and T==set(d['frame'])
assert F == K(H)|J(H,M)|C(M)|J({p},U-{u,v})|K(R|{u,v})|J(T,W)|C(W)|J({p},W[1:])
assert not any(x not in range(22) for f in F for x in f)
w=d['word9']
assert len(w)==22 and set(w)==set(range(9)) and w[p]==w[u]
assert all(w[a]!=w[b] for a,b in F)
N=lambda a:{b if a==v0 else v0 for v0,b in F if a in (v0,b)}
assert N(p)&N(18)=={19} and N(p)&N(21)=={20}
Q=T|{18,19}
assert len(Q)==8 and K(Q)<=F and Q<=(N(p)|N(21))
assert N(p)&(Q|{21})=={18,19,21}
print('22/119: proper nine-word, odd-rim equality premises, and local two-layer contradiction premises')
