"""Independent replay of two hard NANDs, a one-sided root and a quiet positive fan."""
from pathlib import Path
import json,itertools
from rotation import e,rotation
D=json.loads(Path(__file__).with_name('certificate.json').read_bytes())
def G(d):
    P=[]
    assert len(d['pages'])==len(d['rot'])==2
    for p,r in zip(d['pages'],d['rot'],strict=True):
        E=set(map(tuple,p));assert len(E)==len(p) and len(r)==d['n']
        rotation(r,E);P.append(E)
    assert not P[0]&P[1]
    return P
def K(A):return set(itertools.combinations(sorted(A),2))
def J(A,B):return {e(a,b)for a in A for b in B}
def read(Z,P,F,W):
    E=P[0]|P[1]
    assert set(map(int,Z['words']))==set(W)
    for m,w in Z['words'].items():
        assert len(w)==Z['n'] and all(isinstance(c,int) and 0<=c<9 for c in w)
        assert all(w[u]!=w[v]for u,v in E)
        assert int(m)==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(F))
F0=K(range(4))|J(range(4),range(4,9))|{e(4+i,4+(i+1)%5)for i in range(5)}
# K3 joined to a 4-Ore graph: original K4 minus 0--1;
# 0 and 1 split the contacts into a disjoint fresh triangle.
H=(K(range(4))-{(0,1)})|K(range(4,7))|{(0,4),(1,5),(1,6)}
F1=K(range(7,10))|J(range(7),range(7,10))|H
# H is non-3-colourable: in K4 minus an edge, old ends 0,1
# coincide in a 3-colouring; then all three new triangle vertices
# would avoid the same hue. Thus both authority graphs need seven.
for Z,F in zip(D['hard'],(F0,F1),strict=True):
    n=Z['n'];N=n-5;P=G(Z);E=P[0]|P[1]
    r,w,a,b,t=range(N,n);ports=[[a,b],[r,t]]
    assert (Z.get('ports') or Z['flags'])==ports
    assert (Z['root'],Z['well'],Z['leaf'],Z['ctrl'])==(r,w,t,[a,b])
    E0=F|J(range(N),[r,w])|{(r,a),(w,t)}
    assert {f for f in E if max(f)<N}==F
    for u in list(range(N))+[w]:
        assert len({e(a,u),e(b,u)}&E)==1
    assert E==E0|{f for f in E if (a in f or b in f) and not r in f}
    assert sum(map(len,P))==[61,68][N-9]
    assert {f for f in E if t in f}=={(w,t)}
    assert not any(r in f for f in P[1]) and (w,t)in P[1]
    # If a and b agree, their common hue avoids every authority
    # and w. The edge a--r distinguishes r from that hue too.
    # The authority uses at least seven colours; with only nine
    # on the whole graph, r and w then necessarily coincide.
    # The actual edge w--t forbids the two comparisons agreeing.
    read(Z,P,ports,{0,1,2})
    print('hard quiet NAND',n,list(map(len,P)),3,'exact modes')
B=D['one_sided'];P=G(B);r,w=B['root'],B['well']
assert B['n']==12 and (r,w)==(10,11)
assert P[0]|P[1]==F1|J(range(10),(r,w))|{(r,w)}
assert all(e(r,i)in P[0] for i in range(10))
assert {f for f in P[1] if r in f}=={(r,w)}
read(B,P,[],{0})
print('native rank-nine source with one universal spoke on its second sheet',list(map(len,P)))
A=D['compact'];A0=G(A);AE=A0[0]|A0[1]
assert A['n']==11 and A['flags']==[[1,8],[1,9],[2,10]]
assert AE==K(range(8))|K(range(8,11))|{e(u,z)for a,u in A['flags'] for z in range(8)if z not in (0,a)}
# Each tip is either on its mark or one of two backing colours.
# The tip triangle forces one actual mark. The two repeated
# mark1 tips are adjacent, preventing their simultaneous agreement.
read(A,A0,A['flags'],{1,2,4,5,6})
Y=D['fan'];P=G(Y);E=P[0]|P[1];M={int(u):v for u,v in Y['map'].items()}
N=D['hard'][0];S=G(N);r,w,t=N['root'],N['well'],N['leaf'];a,b=N['ctrl']
assert set(M)==set(range(11)) and len(set(M.values()))==11
assert set(M.values())&set(range(14))=={r,t} and (M[1],M[8],M[9])==(r,t,14)
assert (Y['n'],list(map(len,P)))==(23,[58,53])
assert E==(S[0]|S[1])|{e(w,14)}|{e(M[u],M[v])for u,v in AE}
flags=[[M[u],M[v]]for u,v in A['flags']]+[[a,b]]
assert Y['flags']==flags
# A hot common input blocks both same-mark outputs. The compact
# clause forces the real release. Otherwise all five host masks survive.
read(Y,P,flags,{1,2,4,5,6,12})
print('native hard-quiet fan into compact quota: 23/111 with six exact states')
Z=D['feedback'];P=G(Z)
L=Z['left'];LP=G(L);LE=LP[0]|LP[1]
orig=D['hard'][0];O=G(orig)
assert LE==O[0]|O[1] and L['ports']==orig['ports']
read(L,LP,L['ports'],{0,1,2})
r,t=L['ports'][1];a,b=L['ports'][0];w=L['well']
assert (r,a)in LP[0] and not any(r in f for f in LP[1])
rotation(L['cross_ghost'],LP[1]|{e(b,t)})
assert all(t not in f for f in LP[0])
C=Z['right'];C['rot']=C['rotations'];CP=G(C);CE=CP[0]|CP[1]
assert CE==K(range(10))-{tuple(f)for f in C['ports']}
assert C['ports']==[[0,1],[2,3],[4,5]] and 0 not in set(sum((list(f)for f in CP[1]),[])) and 1 not in set(sum((list(f)for f in CP[0]),[]))
T={int(u):v for u,v in Z['map'].items()}
assert set(T)==set(range(10)) and len(set(T.values()))==10
assert (T[0],T[1],T[2],T[3])==(a,b,r,t)
assert set(T.values())&set(range(14))=={a,b,r,t}
assert P[0]|P[1]==LE|{e(T[u],T[v])for u,v in CE}
assert Z['n']==20 and list(map(len,P))==[52,50]
flags=[[T[u],T[v]]for u,v in C['ports']]
assert Z['flags']==flags
# All false would be an ordinary colouring of the complete ten-word
# after restoring the three C gaps. The first two cannot both be true,
# by the hard NAND already checked on L.
read(Z,P,flags,{1,2,4,5,6})
print('reciprocal quiet positive/negative cross-mount: 20/102, five exact modes')
