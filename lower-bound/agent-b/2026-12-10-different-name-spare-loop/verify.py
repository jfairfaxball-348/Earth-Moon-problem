"""Replay a native circuit whose successive equality flags use different real names."""
import json
from pathlib import Path
from itertools import combinations
from rotation import rotation,e

S=Path(__file__).resolve().parent
D=json.loads((S/'certificate.json').read_bytes())
A={0,1,2,3,4,5,7}
def pages(G):
    P=[]
    assert len(G['pages'])==len(G['rot'])==2
    for lst,r in zip(G['pages'],G['rot'],strict=True):
        assert len(r)==G['n']
        E={tuple(f)for f in lst}
        assert len(E)==len(lst)
        rotation(r,E)
        P.append(E)
    assert not P[0]&P[1]
    return P

def word(w,n,E,k):
    assert len(w)==n and all(0<=c<k for c in w)
    assert all(w[u]!=w[v]for u,v in E)

def mode(w,F):
    return sum((w[u]==w[v])<<i for i,(u,v)in enumerate(F))

def check_cell(C):
    P=pages(C);E=P[0]|P[1];a,b=C['inphase'],C['outphase']
    assert C['n']==14 and C['ports']==[[10,11],[8,9],[8,13]]
    assert {f for f in E if 13 in f}=={(12,13)} and (12,13) in P[b]
    assert (8,10) in E
    assert set(combinations(sorted(A),2))<=E
    assert all(e(i,w)in E for i in A for w in (6,12))
    for u,v,w in [(10,11,12),(8,9,6)]:
        assert all(e(u,j) in E or e(v,j) in E for j in A|{w})
    for h,r in enumerate(C['ghost']):
        F={(10,11)} if a==h else set()
        if b==h:F.add((8,13))
        assert not E&F
        rotation(r,P[h]|F)
    # Seven authority colours. In a proper nine-palette word, if both
    # comparisons are equal, the distinct hues on 8 and 10 spend the
    # two unoccupied colours. Well 12 avoids the authority and 10,
    # hence equals 8; its genuine edge to 13 prevents the third equality.
    assert set(map(int,C['words']))==set(range(7))
    for m,w in C['words'].items():
        word(w,14,E,9)
        assert mode(w,C['ports'])==int(m)
        if int(m)&3==3:assert w[8]==w[12]
    return P

C=D['cells']; P=[check_cell(x)for x in C]
assert [sum(map(len,Q))for Q in P]==[57,53]
B=D['ring'];Q=pages(B);E=Q[0]|Q[1]
assert (B['n'],list(map(len,Q)))==(48,[106,106])
assert B['roots']==[0,1,2,3] and B['seams']==[4,5,6,7]
T=[{int(a):b for a,b in t.items()}for t in B['stages']]
assert len(T)==4 and B['types']==[1]*4 and B['phases'] in ([0,1,0,1],[1,0,1,0])
seen=set(range(8));U=[set(),set()]
for i,M in enumerate(T):
    j=(i+1)%4
    assert set(M)==set(range(14)) and len(set(M.values()))==14
    assert (M[10],M[8],M[11],M[13])==(i,j,4+i,4+j)
    private=set(M.values())-set(range(8))
    assert len(private)==10 and not seen&private
    seen|=private
    for h in range(2):
        F={e(M[u],M[v])for u,v in P[1][h^B['phases'][i]]}
        assert not F&(U[0]|U[1])
        U[h]|=F
assert seen==set(range(48)) and U==Q
assert set(e(i,(i+1)%4)for i in range(4))<=E
F=list(zip(B['roots'],B['seams'],strict=True))+[(M[8],M[9]) for M in T]
assert list(map(list,F))==B['flags']
def allowed(m):
    return not any(m>>i&1 and m>>((i+1)%4)&1 and m>>(4+i)&1 for i in range(4))
profile={m for m in range(256)if allowed(m)}
assert len(profile)==161 and set(map(int,B['words']))==profile
for m,w in B['words'].items():
    word(w,48,E,9)
    assert len(set(w[:4]))==4 and mode(w,F)==int(m)
if 'word8' in B:
    word(B['word8'],48,E,8)
print('native two-layer 48/212 relay; exact 161 comparison states, all four root hues distinct in every supplied witness')
K=pages(D['k4']); assert D['k4']['n']==48
assert K==[Q[0]|{(0,2),(1,3)},Q[1]]
assert set(combinations(range(4),2))<=K[0]|K[1]
for w in B['words'].values():
    word(w,48,K[0]|K[1],9)
if 'word8' in B:
    word(B['word8'],48,K[0]|K[1],8)
print('native two-layer 48/214 with literal K4 roots; all 161 modes also survive the physical root diagonals')
# Independent proof of A's mounted positive quota and the new exact cross profile.
G=D['quota'];GP=pages(G);GE=GP[0]|GP[1]
assert G['n']==13 and len(GE)==63
assert set(combinations(range(8),2))<=GE
assert set(combinations(range(8,13),2))<=GE
GF=G['flags'];pool={2,7}
assert GF==[[5,8],[3,9],[6,10],[1,11],[4,12]]
for mark,tip in GF:
    assert {q for q in range(8)if e(q,tip)not in GE}==pool|{mark}
# A nonmatching tip uses one of three nonmark colours: two pool hues
# and the sole hue outside the frame. The five tips form a clique.
U=D['cross'];UE=pages(U)
assert U['n']==24 and list(map(len,UE))==[61,58]
M={int(a):b for a,b in U['mapping'].items()}
assert len(M)==14 and len(set(M.values()))==14 and set(M)==set(range(14))
assert set(M.values())&set(range(13))=={1,5,11}
assert (M[8],M[10],M[13])==(1,5,11)
assert e(1,5) in GE
assert UE==[GP[h]|({e(M[u],M[v])for u,v in P[0][1-h]}-GE) for h in range(2)]
UF=GF+[[M[u],M[v]] for u,v in C[0]['ports']]
assert U['flags']==UF and UF[-1]==UF[3]
ok={m+32*a+64*b+128*((m>>3)&1)
    for m in range(32)if m.bit_count()>=2
    for a in range(2)for b in range(2)if not ((m>>3)&1 and a and b)}
assert set(map(int,U['words']))==ok and len(ok)==89
for m,w in U['words'].items():
    word(w,24,UE[0]|UE[1],9)
    assert mode(w,UF)==int(m)
print('native 24/119 A/B cross-mount, 89 exact states, one physical quota flag also the output')
