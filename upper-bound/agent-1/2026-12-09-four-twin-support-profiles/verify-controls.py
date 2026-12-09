from pathlib import Path
import itertools as I
import json
D=Path(__file__).resolve().parent

def geom(x):
    P=[set(map(tuple,q))for q in x['pages']]
    assert not P[0]&P[1]
    for Q,R in zip(P,x['rotations'],strict=True):
        assert len(R)==x['n']
        darts={(a,b)for a,L in enumerate(R)for b in L}
        assert len(darts)==sum(map(len,R)) and all((b,a)in darts for a,b in darts)
        assert {tuple(sorted((a,b)))for a,b in darts}==Q
        assert all(0<=a<b<x['n']for a,b in Q)
        remaining=set(range(x['n']))
        while remaining:
            S=[remaining.pop()]
            for u in S:
                for v in R[u]:
                    if v in remaining:
                        remaining.remove(v); S.append(v)
            W={(a,b)for a in S for b in R[a]}
            m=len(W)//2; f=int(not W)
            while W:
                a,b=o=min(W)
                while True:
                    W.remove((a,b));L=R[b];a,b=b,L[(L.index(a)+1)%len(L)]
                    if (a,b)==o:break
                f+=1
            assert len(S)-m+f==2
    return P

def components(E,S):
    N={u:{u}for u in S}
    for u,v in E:
        if u in S and v in S:
            Q=N[u]|N[v]
            for a in Q:N[a]=Q
    return N

for name in ('connected-control.json','triangle-free-control.json','triangle-free-c7-control.json'):
    z=json.loads((D/name).read_text());P=geom(z);E=set.union(*P)
    T=set(range(4)); A=set(range(4,12))
    assert z['n']==12 and len(E)=={'connected-control.json':44,'triangle-free-control.json':42,'triangle-free-c7-control.json':45}[name]
    assert set(I.combinations(sorted(T),2))|set(I.product(T,A))<=E
    assert all(sum(a in e for e in E)==11 for a in T)
    C=[components(q,T)for q in P]
    B={a:[{min(C[i][t])for t in T if (t,a)in P[i]}for i in (0,1)]for a in A}
    F={e for e in E if set(e)<=A}
    forced={(a,b)for a,b in I.combinations(sorted(A),2)if all(B[a][i]&B[b][i]for i in (0,1))}
    assert forced<=F
    if name!='triangle-free-c7-control.json':assert forced==F
    if name.startswith('connected'):
        assert all(C[i][0]==T for i in (0,1))
        assert F==set(I.combinations(range(4,8),2))
        w=z['word8']; expected=8
        assert set(I.combinations(range(8),2))<=E
    elif name=='triangle-free-control.json':
        assert not {e for e in P[0]if set(e)<=T}
        assert F=={(4,6),(5,6),(7,9),(8,9)}
        w=[0,1,2,3,4,4,5,4,4,5,4,4]; expected=6
        assert set(I.combinations([0,1,2,3,4,6],2))<=E
    else:
        assert not {e for e in P[0]if set(e)<=T}
        R=z['cycle']; assert len(R)==len(set(R))==7 and set(R)==A-{z['isolate_on_W']}
        assert F=={tuple(sorted((a,b)))for a,b in zip(R,R[1:]+R[:1])}
        w=[0,1,2,3]+[4]*8
        for a,c in zip(R,[4,5,4,5,4,5,6]):w[a]=c
        expected=7  # The join of a four-clique and an odd cycle needs 4+3.
        assert not any(not set(I.combinations(S,2))&F for S in I.combinations(sorted(R),4))
    assert len(set(w))==expected and all(w[a]!=w[b]for a,b in E)
    print(name,'planar pages',list(map(len,P)),'exact colours',expected)
