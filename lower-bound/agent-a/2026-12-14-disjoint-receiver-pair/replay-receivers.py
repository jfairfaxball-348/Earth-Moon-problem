"""Replay complementary satellites and a universal colour for seven fixed charts."""
from itertools import combinations,product
import json
from pathlib import Path
here=Path(__file__).parent
def read(f):return json.loads((here/f).read_text())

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

def check(d):
    n=d['n'];E=set(map(tuple,d['edges']))
    P=[set(map(tuple,q))for q in d['pages']]
    assert d['status']=='CONTROL' and len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
    assert len(P)==len(d['rot'])==2 and P[0]|P[1]==E and not P[0]&P[1]
    for p,r in zip(P,d['rot']):faces(n,p,r)
    w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    return E,P

def face_sets(r):
    T={(a,b)for a,L in enumerate(r)for b in L}
    while T:
        a,b=start=min(T);F=set()
        while (a,b) in T:
            T.remove((a,b));F.add(a)
            a,b=b,r[b][r[b].index(a)-1]
        assert (a,b)==start
        yield F

def scopes(P,R,n,w):
    for p,r in zip(P,R):
        faces(n,p,r)
        reached={0};todo=[0]
        for a in todo:
            for b in r[a]:
                if b not in reached:reached.add(b);todo.append(b)
        assert len(reached)==n
    T=set()
    for A,B in product(*[list(face_sets(r))for r in R]):
        for K in combinations(sorted(A|B),9):
            assert len({w[u]for u in K})<=8
            T.add(K)
    return T

def main():
    d=read('native-independent.json');base=d['base']
    G,P=check(base);E,Q=check(d)
    U,V=map(set,d['sets']);assert len(U)==len(V)==9 and not U&V and max(U|V)<31
    assert len(G)==190 and len(E)==208 and d['n']==37 and base['n']==35
    assert E==G|{(u,35)for u in U}|{(u,36)for u in V}
    assert d['transfer']==[[22,25],None]
    move=(22,25);j=int(move in P[1])
    assert all((Q[i]&G)==(P[i]-{move}if i==j else P[i]|{move})for i in (0,1))
    assert list(map(len,Q))==[104,104]
    N=[set()for _ in range(37)]
    for a,b in E:N[a].add(b);N[b].add(a)
    def clique(S,k):
        while len(S)>=k:
            x=min(S);S.remove(x)
            if k==1 or clique(S&N[x],k-1):return True
        return False
    assert not clique(set(range(37)),8)
    L0=[{u for u,v in G if v==x and u<31}for x in range(31,35)]
    C=[(a-31,b-31)for a,b in G if a>=31]
    rows=[]
    for w in sum(d['unique'],[]):
        assert len(w)==31 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in G if b<31)
        opts=[set(range(9))-{w[u]for u in U}for U in L0]
        fibre=[w+list(z)for z in product(*opts)if all(z[a]!=z[b]for a,b in C)]
        sizes=[tuple(9-len({z[u]for u in K})for K in (U,V))for z in fibre]
        rows.append([len(fibre),sum(a for a,b in sizes),sum(b for a,b in sizes),sum(a*b for a,b in sizes)])
    assert rows==d['expected']==[[3,0,6,0],[21,0,42,0],[23,46,0,0],[4,8,0,0]]
    c=read('chart-cover.json');assert c['n']==35 and len(c['words'])==1
    w=c['words'][0];assert len(w)==35 and all(w[a]!=w[b]for a,b in G)
    union=set();Q2=set()
    assert len(c['layouts'])==7
    for L in c['layouts']:
        R=L['rot'];mv=L['transfer'];M=P[:]
        if mv:
            mv=tuple(mv);h=int(mv in P[1]);assert mv in P[h]
            M[h]=M[h]-{mv};M[1-h]=M[1-h]|{mv}
        chart=scopes(M,R,35,w)
        union|=chart;Q2.update(combinations(sorted(chart),2))
    assert len(union)==111 and len(Q2)==6085
    print('37/208, 104+104, four complementary projected cuts; one old word serves all 111 supports in seven fixed charts')

if __name__=='__main__':main()
