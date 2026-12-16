"""Recompute planar rotations, nine-colouring, and literal comparison cuts."""
from itertools import product
from pathlib import Path
import json,sys

def faces(n,P,R):
    assert len(R)==n and all(len(row)==len(set(row)) for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    todo=set(range(n))
    while todo:
        q=[min(todo)];todo.remove(q[0])
        for u in q:
            for v in R[u]:
                if v in todo:todo.remove(v);q.append(v)
        if len(q)==1:continue
        F={(u,v) for u in q for v in R[u]};m=len(F)//2;k=0
        while F:
            x,y=start=min(F);k+=1
            while (x,y) in F:
                F.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
            assert (x,y)==start
        assert len(q)-m+k==2

def read(p):return json.loads(Path(p).read_text())

def verify(g,b,measure):
    n=g['n'];k=b['n'];assert n==k+2 and g['status']=='CONTROL'
    assert len(g['edges'])==len(E:=set(map(tuple,g['edges']))) and all(0<=u<v<n for u,v in E)
    P=[set(map(tuple,p))for p in g['pages']]
    assert len(P)==len(g['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==E
    for p,r in zip(P,g['rot']):faces(n,p,r)
    A=[set(map(tuple,p))for p in b['pages']]
    u,j=g['transfer']
    if u is not None:A[j].remove(tuple(u));A[1-j].add(tuple(u))
    assert [{e for e in p if e[1]<k}for p in P]==A
    H,J=g['tour'];assert (len(H),len(J))==(10,9)
    B=(k,k+1)
    assert E-(A[0]|A[1])=={(u,k)for u in H}|{(u,k+1)for u in J}|{B}
    assert B in P[g['bridge_page']]
    def word(w,d,S):
        assert len(w)==d and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in S)
    word(g['word9'],n,E)
    def palettes(w):
        word(w,k,A[0]|A[1]);return [set(range(9))-{w[u]for u in T}for T in (H,J)]
    w0,w1=g['rejected']
    L0,L1=palettes(w0);R0,R1=palettes(w1)
    assert not L0 and L1 and R0 and not R1
    M,N=palettes(g['coincidence']);assert len(M)==1 and M==N
    bridge_word=g['coincidence']+list(M)+list(N)
    word(bridge_word,n,E-{B})
    essential=set()
    for i,W in enumerate(g['deletion_words']):
        for a,w in W:
            e=(a,k+i)
            assert e in E and w[a]==w[k+i]
            word(w,n,E-{e})
            L=palettes(w[:k]);assert not L[i]
            essential.add(e)
    assert essential==E-(A[0]|A[1])-{B}
    N0=[{v if u==a else u for u,v in E if a in (u,v)}for a in range(n)]
    def clique(S,k):
        while len(S)>=k:
            u=S.pop()
            if k==1 or clique(S&N0[u],k-1):return True
        return False
    assert not clique(set(range(n)),8)
    I=next(C for C in __import__('itertools').combinations(range(n),4)
           if all(e not in E for e in __import__('itertools').combinations(C,2)))
    actual=(n,len(E),tuple(map(len,P)),6*n-12-len(E))
    assert actual==measure
    print(actual,'independent four',I,'palette sizes',[(len(a),len(b))for a,b in ((L0,L1),(R0,R1),(M,N))], 'essential contacts + bridge',len(essential)+1)

if __name__=='__main__':
    assert len(sys.argv)==3, 'pass #1393 cross-factor-controls.json and #1414 lean-mixed.json'
    a,b=map(read,sys.argv[1:]);a=a['donor']
    for f,g,M in [('cross-factor-pair.json',a,(43,217,(108,109),29)),('lean-pair.json',b,(39,205,(100,105),17))]:
        verify(read(Path(__file__).with_name(f)),g,M)
