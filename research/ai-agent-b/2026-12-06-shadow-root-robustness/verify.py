"""Deterministic independent-group and replacement-deck bounds."""
import collections
import itertools as it
import json
from pathlib import Path

D = Path(__file__).resolve().parent
roots = json.loads((D/'roots.json').read_text())
assert list(roots)==[f'root-{i:02}' for i in range(10)]
BIG=(1<<21)-1

def scan(E,cap):
    A=[0]*21
    for u,v in E:
        A[u]|=1<<v;A[v]|=1<<u
    parts=collections.Counter()
    base=[]
    for S in it.combinations(range(21),1):
        assert A[S[0]].bit_count()>=8
    def walk(B,next_v,inside):
        k=B.bit_count()
        if k:
            S=[v for v in range(21) if 1<<v&B]
            T=[v for v in range(21) if not 1<<v&B]
            f=[(A[v]&B).bit_count() for v in T]
            N=[n for n in f if n]
            if inside==0:
                parts['baseline']+=1
                assert len(N)-len(S)-5>=2
            if k>=4:
                remaining=cap-inside
                m=len(N)
                for u in sorted(N):
                    if u>remaining:break
                    m-=1;remaining-=u
                if m<=k+5:
                    parts['boundary']+=1
                    d=sum(max(0,8-(A[u]&~B).bit_count()) for u in S)
                    if d<=cap:
                        parts['degree']+=1
                        assert k==4
                        base.append((S,T,inside))
        for v in range(next_v,21):
            i=inside+(A[v]&B).bit_count()
            if i<=cap:walk(B|1<<v,v+1,i)
    walk(0,0,0)
    return parts,base,A

def profiles(E,base,A):
    full=[]
    for S,T,inside in base:
        T=set(T);B=sum(1<<v for v in S)
        inside_edges={e for e in E if e[0] in S and e[1] in S}
        assert len(inside_edges)==inside
        for Z in it.combinations(sorted(T),9):
            Z=set(Z);Zmask=sum(1<<v for v in Z)
            lost=sum((A[v]&B).bit_count() for v in T-Z)
            if lost+inside>5:continue
            base_novel=sum(8-(A[v]&Zmask).bit_count() for v in S)
            if base_novel>5:continue
            for miss in it.permutations(sorted(Z),4):
                extra=sum(bool(A[v]&(1<<w)) for v,w in zip(S,miss))
                if lost+inside+extra>5 or base_novel+extra>5:continue
                R=inside_edges.copy();B0=set()
                for v,w in zip(S,miss):
                    want=Z-{w}
                    R|={tuple(sorted((v,u))) for u in T-want if A[v]>>u&1}
                    B0|={tuple(sorted((v,u))) for u in want if not A[v]>>u&1}
                assert len(B0)==5 and len(R) in (4,5)
                full.append([S,sorted(Z),list(miss),sorted(R),sorted(B0)])
    return full

rows=[]
for (name,r),nb,ns,n5 in zip(roots.items(),
   (207,210,257,257,249,255,229,222,209,227),
   (26,26,60,55,60,60,43,43,26,43),
   (114,0,150,90,0,0,0,0,0,0)):
    E={tuple(e) for e in r}
    assert len(E)==99 and all(0<=u<v<21 for u,v in E)
    c,b,A=scan(E,4)
    assert c['baseline']==nb and c['boundary']==ns and not b
    d,v,A=scan(E,5)
    p=profiles(E,v,A)
    assert len(p)==n5
    rows.append(dict(name=name,old=r,cases=p))
    print(name,'groups',nb,'boundary at four',ns,'local profiles at five',n5)
assert sum(len(r['cases']) for r in rows)==354
if __name__=='__main__' and '--deck' in __import__('sys').argv:
    print(json.dumps(rows,separators=(',',':')))
