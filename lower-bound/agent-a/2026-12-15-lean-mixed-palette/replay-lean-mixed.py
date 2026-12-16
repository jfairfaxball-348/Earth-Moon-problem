"""Use #1411 lean-remount.json, #1409 joint-palette.json, and #1406 four-folds.json + replay-four-folds.py."""
from itertools import combinations,product
from pathlib import Path
import json,runpy,sys
def read(p):return json.loads(Path(p).read_text())
base,b,donor=map(read,sys.argv[1:4]);lib=runpy.run_path(sys.argv[4])
z=read(Path(__file__).with_name('lean-mixed.json'));C,Q=lib['check'](z)
A={tuple(e)for e in base['edges']};P=[set(map(tuple,p))for p in base['pages']]
N={(24,33),(28,33)};assert C==A|N and len(C)==185 and not lib['clique8'](37,C)
f={(21,25),(21,27)};assert Q==[(P[0]^f)|N,P[1]^f] and list(map(len,Q))==[90,95]
def e(a,b):return tuple(sorted((a,b)))
M=[donor['new']['map'][u]for u in donor['B']['label_map']]
F={tuple(e)for e in donor['parent']['edges']if e[1]<41}
lib['verify_donor']({'donor_blocks':donor['B']['donor_blocks']},F)
assert {e(M[a],M[b])for a,b in F}<=A
H,J=b['H'],b['J'];assert H==list(range(22,30)) and J==[11,21,22,25,26,32,33,34]
def patterns(S,p=()):
 if len(p)==len(S):
    if len(set(p))<8:yield p
    return
 for h in range(max(p,default=-1)+2):
    if all(h!=q or e(S[i],S[len(p)])not in C for i,q in enumerate(p)):
        yield from patterns(S,p+(h,))
for S,F in [(H,[11,21]),(J,[23,27])]:
 assert e(*F)in C and all(e(u,v)in C for u,v in product(S,F))
old,new=map(lambda S:set(patterns(S)),(H,J))
assert len(old)==10 and len(new)==11
W=set(product(old,new))
def norm(w):
 m={};return tuple(m.setdefault(c,len(m))for c in w)
def valid(w,p,q,E):
 assert len(w)==37 and all(0<=v<9 for v in w) and all(w[a]!=w[b]for a,b in E)
 assert (norm(w[u]for u in H),norm(w[u]for u in J))==(p,q)
V={(tuple(p),tuple(q)):w for p,q,w in z['live']}
assert len(V)==98 and V.keys()<=W
for (p,q),w in V.items():valid(w,p,q,C)
assert {p for p,q in V}==old and {q for p,q in V}==new
dead=sorted(W-V.keys())
assert dead==[(tuple(p),tuple(q))for p,q,_ in z['dead']]
assert len(dead)==len(z['arms'])==12
for (p,q),arms in zip(dead,z['arms']):
 h=dict(zip(H,p));j=dict(zip(J,q))
 assert len({h[u]for u in [22,25,26,23,24,27,28]})==7
 assert j[33] not in {j[u]for u in [11,21,22,25,26]}
 assert all(e(33,u)in C for u in [23,24,27,28])
 # 33 avoids the seven old hues, plus both distinct colours missing from H,
 # because those are used by 11 and 21.
 for a,w in zip(sorted(N),arms):valid(w,p,q,C-{a})

small=z['small'];U=small['labels'];assert U==sorted(set(H)|set(J))
S=[{e(U.index(a),U.index(b))for a,b in p if a in U and b in U}for p in Q]
E=set(map(tuple,small['edges']));assert S==[set(map(tuple,p))for p in small['pages']]
assert E==S[0]|S[1] and len(E)==61 and list(map(len,S))==[31,30]
for p,r in zip(S,small['rot']):lib['faces'](13,p,r)
w=small['word8'];assert len(w)==13 and set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in E)
assert min(len(set(p))for p in old)==6
print('37/185 exact nine, 13/61 exact eight; exactly 98 joint patterns, all marginals intact, both single arms extend all 12 cuts.')

# Minimum-size boundary carrying an exclusion that needs both added edges.
X={e(U.index(a),U.index(b))for a,b in N}
def full(A):
 def visit(i,b):
    if i==13:
        yield tuple(next(j for j,x in enumerate(b)if i in x)for i in range(13));return
    for C in b:
        if any((u,i)in A for u in C):continue
        C.add(i);yield from visit(i+1,b);C.remove(i)
    if len(b)<9:yield from visit(i+1,b+[{i}])
 return list(visit(0,[]))
def proj(W,S):return {norm(w[u]for u in S)for w in W}
G=full(E);F1,F2=[full(E-{x})for x in sorted(X)]
assert len(G)==144 and len(full(E-X))==210
res={}
for k in range(2,7):
 for S in combinations(range(13),k):
    W=proj(G,S)
    L=(proj(F1,S)&proj(F2,S))-W
    if L:res[tuple(U[i]for i in S)]=(len(W),L)
assert res=={(23,24,25,27,28,32):(14,{(0,1,2,3,4,2)})}
B0={23,24,25,27,28,32}
assert sum(U[a]in B0 and U[b]in B0 for a,b in E)==9
print('Unique minimum six-port relation; no size-two through size-five joint-only cut. Exactly 14 projected states, with a 15th state on both single-arm versions.')

thin=read(Path(__file__).with_name('strip.json'));a={tuple(e)for e in thin['edges']}
assert a<=E and len(a)==44 and X<=a
q=[{tuple(e)for e in p}for p in thin['pages']]; assert q[0]|q[1]==a and not q[0]&q[1]
for p,r in zip(q,thin['rot']):lib['faces'](13,p,r)
assert all(thin['word9'][i]!=thin['word9'][j]for i,j in a)
S=thin['ports'];p=tuple(thin['pattern'])
assert [U[i]for i in S]==[23,24,25,27,28,32]
assert p==(0,1,2,3,4,2) and p not in proj(full(a),S)
for arm,x in zip(thin['arms'],sorted(X)):
 assert len(arm)==13 and all(0<=h<9 for h in arm) and all(arm[i]!=arm[j]for i,j in a-{x})
 assert norm(arm[i]for i in S)==p
print('13/44 stripped kernel preserves the strict joint six-port cut.')
