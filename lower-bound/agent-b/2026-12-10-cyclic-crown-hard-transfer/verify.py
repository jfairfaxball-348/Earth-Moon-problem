"""Replay exact cyclic matching polarity transfer using standard Python only."""
from itertools import combinations
from pathlib import Path
import json
from rotation import rotation,e
D=json.loads(Path(__file__).with_name('transfer.json').read_bytes())
def sphere(z):
    assert len(z['pages'])==len(z['rot'])==2
    A=[]
    for p,r in zip(z['pages'],z['rot'],strict=True):
        E=set(map(tuple,p))
        assert len(E)==len(p) and len(r)==z['n']
        rotation(r,E);A.append(E)
    assert not A[0]&A[1]
    return A
def state(w,flags):
    return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(flags))
def words(z,E,flags,allowed):
    assert set(map(int,z['words']))==allowed
    for i,w in z['words'].items():
        assert len(w)==z['n'] and all(type(x)is int and 0<=x<9 for x in w)
        assert all(w[u]!=w[v] for u,v in E)
        assert int(i)==state(w,flags)
H=D['atom']; C=D['chart']
A=sphere(H); E=A[0]|A[1]
assert H['n']==14 and len(E)==61
auth=set(H['authority'])|set(H['rim']);r,w,t=H['root'],H['well'],H['leaf'];u,v=H['ctrl']
assert len({r,w,t,u,v})==5 and auth==set(range(14))-{r,w,t,u,v}
assert H['ports']==[[u,v],[r,t]]
assert all(t not in f for f in A[0]) and all(r not in f for f in A[1])
assert all(e(a,x) in E for a in auth for x in [r,w])
assert all(e(a,u) in E or e(a,v) in E for a in auth)
assert e(r,u) in E or e(r,v) in E
assert e(w,u) in E or e(w,v) in E
assert e(w,t) in E
# Authority is K4 joined to C5, so needs seven colours.
clique={a for a in auth if all(a==b or e(a,b) in E for b in auth)}
assert len(clique)==4
cycle=auth-clique
assert all(sum(e(a,b) in E for b in cycle if a!=b)==2 for a in cycle)
# If u=v, their hue is not in auth and is neither r nor w's hue.
# r,w see auth, so they must use the only remaining hue in a nine-word.
# t is physically adjacent to w, hence the two comparisons cannot both agree.
words(H,E,H['ports'],{0,1,2})

B=sphere(C)
assert C['n']==11 and C['blocks']==[6]
gaps=list(map(tuple,C['ports']))
assert set(gaps)=={e(i,(i+1)%6) for i in range(6)}
assert B[0]|B[1]==set(combinations(range(11),2))-set(gaps)
def match(K):
    xs=[x for i,p in enumerate(gaps) if K>>i&1 for x in p]
    return len(xs)==len(set(xs))
cw={m for m in range(64) if m.bit_count()>=2 and match(m)}
assert len(cw)==11
words(C,B[0]|B[1],gaps,cw)
# Every colour class in the crown is singleton or one omitted pair; at
# least two omitted pairs must be monochromatic. Thus cw is complete.

P=sphere(D); Y=[Q.copy() for Q in B]; seen=set(range(11)); flags=[]
for f,raw in zip(gaps,D['maps'],strict=True):
    m={int(i):x for i,x in raw.items()}
    assert set(m)==set(range(14)) and len(set(m.values()))==14
    assert [m[r],m[t]]==list(f) and seen&set(m.values())==set(f)
    seen|=set(m.values());flags.append(tuple(m[i]for i in (u,v)))
    for j in range(2):Y[j]|={e(m[a],m[b])for a,b in A[j]}
assert Y==P and seen==set(range(D['n'])) and flags==list(map(tuple,D['controls']))
assert D['n']==83 and list(map(len,P))==[223,192]
possible={m for m in range(64) if any(not m&c for c in cw)}
assert len(possible)==51
words(D,P[0]|P[1],flags,possible)
print('83/415: two spherical sheets; 51 exact control modes; at least two disjoint cold crown positions')
