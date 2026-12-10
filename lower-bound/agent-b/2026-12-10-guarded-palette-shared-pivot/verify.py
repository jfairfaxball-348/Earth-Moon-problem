"""Check native partly guarded decoder variants and their shared pivots. Python standard library only."""
from itertools import combinations,product
from pathlib import Path
import json

def e(u,v):
    return tuple(sorted((u,v)))

def plane(n,page,rotation):
    assert len(rotation)==n
    assert all(len(x)==len(set(x))for x in rotation)
    darts={(v,u)for v,ns in enumerate(rotation)for u in ns}
    assert len(darts)==2*len(page) and darts=={d for u,v in page for d in ((u,v),(v,u))}
    todo=set(range(n))
    while todo:
        seed=min(todo);W={seed};stack=[seed]
        while stack:
            for v in rotation[stack.pop()]:
                if v not in W:W.add(v);stack.append(v)
        todo-=W
        if len(W)==1:continue
        L={(u,v)for u,v in darts if u in W}
        m=len(L)//2;f=0
        while L:
            start=min(L);u,v=start
            while True:
                L.remove((u,v));q=rotation[v]
                u,v=v,q[(q.index(u)-1)%len(q)]
                if (u,v)==start:break
            f+=1
        assert len(W)-m+f==2


def K(Q):return set(combinations(sorted(Q),2))
def es(E):return set(map(tuple,E))

def graph(d):
    n=d['n'];P=[es(p)for p in d['pages']]
    assert len(P)==2 and not P[0]&P[1]
    assert all(0<=u<v<n for E in P for u,v in E)
    for p,r in zip(P,d['rot']):plane(n,p,r)
    return P,set.union(*P)

def word(n,E,w,k):
    assert len(w)==n and all(type(x)is int and 0<=x<k for x in w)
    assert all(w[u]!=w[v]for u,v in E)

def read(F,R,co):
   a=list(R[0]);b=list(R[1]);c=list(R[2]);top={0,6,7,8}
   Z=[top-set(a),top-set(b),(top|({2}if not co else set()))-set(c)]
   return [x for x in product(*Z)if len(set(x))==3]

def templates(flag):
    A=set(range(6));R=[(7,10),(8,11),(6,9)];V=[12,13,14]
    D=K(A)|K(V)|set(R)
    for i,(x,y) in enumerate(R):
        if i<2:D|={e(a,z)for a,z in product(A,[x,y])}
        D|={e(x,V[i]),e(y,V[i])}
    D|={e(v,a)for v,a in product(V[:2],range(1,6))}
    D|={e(14,a)for a in ([1,2,3,4,5]if flag else [1,3,4,5])}
    return D,R,V

def count(d,p,flag,design):
    E,rails,V=templates(flag);n=d['n']
    E1={e(p[x],p[y])for x,y in E};assert E1==design
    word(n,E1,d['word9'],9)
    GG=[[p[i]for i in q]for q in rails]
    C={p[i]:i for i in range(6)};co=0;parts=0;cases=0
    S=list(combinations(range(6,9),2));T=list(combinations(range(9),2))
    for X,Y,Z in product(S,S,T):
      for q in product(*(tuple(set(q0))for q0 in [X,X,Y,Y,Z,Z])):
        if q[0]==q[1]or q[2]==q[3]or q[4]==q[5]:continue
        W=dict(C);truth=True
        for s,a0 in zip(sum(GG,[]),q):
          if s in W and W[s]!=a0:truth=False;break
          W[s]=a0
        if not truth:continue
        R=read(W,[q[:2],q[2:4],q[4:]],flag)
        assert bool(R)==(not flag or not (set(q[:2])==set(q[2:4])==set(q[4:])))
        parts+=bool(R);co+=1
        for u in R:
          A=[W[j]if j in W else u[[p[z]for z in V].index(j)] for j in range(n)]
          word(n,E1,A,9)
          if q[1]==q[3]and q[0]==q[2]==q[4]and p[7]==p[8]==p[6]:
            cases+=1
            assert u[2] in {q[1],2}-{q[5]}
            if q[5]==2:assert u[2]==q[1]
            if q[5]==q[1]:assert u[2]==2
    return co,parts,cases

def K_edges(S):return set(combinations(sorted(S),2))
def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    for i,d in enumerate(D['thick']):
        _,E=graph(d);n=d['n'];J=es(d['ghosts'])
        for P,r in zip(d['pages'],d['ghost_rot']):plane(n,es(P)|J,r)
        total,passed,_=count(d,{j:j for j in range(15)},i==0,E)
        assert (total,passed)==(2592,2568 if i==0 else 2592)
        print('native exact-nine guarded decoder',n,len(E),passed,'oriented legal modes; four simultaneous rails')
    for d in D['folded']:
        _,E=graph(d);n=d['n'];p={int(i):j for i,j in d['map'].items()}
        flag=d['source_index']==0
        for R in d['ghost_records']:
            f=e(*R['edge'])
            for P,J in zip(d['pages'],R['rot']):plane(n,es(P)|{f},J)
        tot,good,cases=count(d,p,flag,E)
        if n==14:assert (tot,good)==(864,852 if flag else 864)
        else:
            assert n==13 and not flag and (tot,good)==(96,96) and cases
            C={p[z]for z in [1,2,3,4,5,7]}
            R=[p[z]for z in [0,10,12,13,11]]
            K=C|set(R)
            assert E&K_edges(K)==K_edges(C)|{e(a,b)for a,b in product(C,R)}|{e(x,y)for x,y in zip(R,R[1:]+R[:1])}
        print('native shared-pivot',n,len(E),good,'oriented modes, controlled-copy rows',cases)
if __name__=='__main__':main()
