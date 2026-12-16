"""Python only. Args: remount.json, replay-four-folds.py, and B's joint-palette.json."""
from itertools import permutations
from pathlib import Path
import json,runpy,sys
def load(f):return json.loads(Path(f).read_text())
d=load(sys.argv[1]);check=runpy.run_path(sys.argv[2])['check'];b=load(sys.argv[3])
g=load(Path(__file__).with_name('mixed-port.json'))
A,P=check(d);C,Q=check(g);N=set(map(tuple,g['added']));D=set(map(tuple,g['removed']))
assert N=={(24,32),(24,33)} and D=={(25,26),(26,27)}
assert C==(A-D)|N and list(map(len,Q))==[116,123]
assert Q[0]==(P[0]-D-{(22,25)})|N and Q[1]==P[1]|{(22,25)}
assert not runpy.run_path(sys.argv[2])['clique8'](45,C)
H,J=b['H'],b['J'];assert H==list(range(22,30)) and J==[11,21,22,25,26,32,33,34]
def norm(w):
 m={};return tuple(m.setdefault(c,len(m))for c in w)
def valid(w,p,q,E):
 assert len(w)==45 and all(0<=i<9 for i in w) and all(w[u]!=w[v]for u,v in E)
 assert (norm(w[i]for i in H),norm(w[i]for i in J))==(p,q)
W={}
for p,row in zip(b['W'],b['words']):
 for q,w in zip(b['P'],row):
    k=(tuple(p),tuple(q))
    if all(w[u]!=w[v]for u,v in A):
        valid(w,*k,A);W[k]=w
assert len(W)==110
live={(tuple(p),tuple(q)):w for p,q,w in g['live']}
assert len(live)==103 and set(live)<=set(W)
for k,w in live.items():valid(w,*k,C)
z=sorted(set(W)-set(live));assert len(z)==7==len(g['arms'])
assert len({p for p,q in live})==10 and len({q for p,q in live})==11
for (p,q),arms in zip(z,g['arms']):
 for e,w in zip(sorted(N),arms):valid(w,p,q,C-{e})
 h=dict(zip(H,p));j=dict(zip(J,q))
 base=set(H)&set(J)
 assert len({h[i]for i in [22,25,26,23,27,24]})==6
 assert len({j[i]for i in [22,25,26,11,21,32,33]})==7
 assert all(tuple(sorted((u,v)))in C for u in [11,21]for v in [23,27,24])
 assert all(tuple(sorted((u,v)))in C for u in [32,33]for v in [23,27,24])
 # The four distinct values at 11,21,32,33 avoid the three shared colours
 # by q, and the three extra old colours (at 23,27,24) by literal adjacency.
 # All six forbidden colours are pairwise distinct by p, so only three remain.
print('45/239 [116+123]. The old 110 joint profiles retain both marginals but lose exactly seven pairs. Each missing pair extends with either comparison removed.')
