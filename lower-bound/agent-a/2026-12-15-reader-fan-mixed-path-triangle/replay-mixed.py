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

from itertools import combinations,product
def read(p):return json.loads(Path(p).read_text())
p,b,c=map(read,sys.argv[1:]);root=Path(__file__).parent
g=read(root/'mixed.json');W=sum((read(root/f'mode-words-{j}.json')for j in range(3)),[])
n,k=g['n'],b['n'];assert (n,k,g['status'])==(34,31,'CONTROL')
A=set(map(tuple,g['edges']));E=set(map(tuple,p['edges']))
P=[set(map(tuple,q))for q in p['pages']]
Q=[set(map(tuple,q))for q in g['pages']]
assert len(g['edges'])==len(A)==176 and all(0<=u<v<n for u,v in A)
assert list(map(len,Q))==[90,86] and Q[0].isdisjoint(Q[1]) and Q[0]|Q[1]==A
assert g['transfers']==[[[12,32],1]] and g['bridge_page']==1
P[1].remove((12,32));P[0].add((12,32));P[1].add((31,33))
assert Q==P and A==E|{(31,33)}
for q,r in zip(Q,g['rot']):faces(n,q,r)
T=g['taps'];assert list(map(len,T))==[8,7,8]
B=set(map(tuple,b['edges']));C=set(combinations(range(k,n),2))
assert A==B|{(v,k+i)for i,T0 in enumerate(T)for v in T0}|C
def word(w,N,D):
    assert len(w)==N and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in D)
def cols(W,C):return sum(all(w[a-k]!=w[b-k]for a,b in C)for w in product(*W))
def lists(w):return [set(range(9))-{w[u]for u in u0}for u0 in T]
def mode(w):return tuple(norm([w[m[i]]for i in c['ports']])for m in b['maps'])
def norm(w):
    C={}
    return tuple(C.setdefault(v,len(C))for v in w)
for w,shape in [(g['blocked'],[{1},{1,4},{4}]),(g['compare_blocked'],[{0},{0,8},{0}]),(g['same_two'],[{0,1}]*3)]:
    word(w,k,B)
    assert all(len(set(t))==3 for t in mode(w))
    assert lists(w)==shape and cols(shape,C)==0
X=[(31,32),(32,33),(31,33)];C0=set(X[:2]);C1={X[2]}
assert cols(lists(g['blocked']),C0)==0 and cols(lists(g['blocked']),C1)>0
assert cols(lists(g['compare_blocked']),C0)>0 and cols(lists(g['compare_blocked']),C1)==0
assert all(cols(lists(g['same_two']),C-{e})==2 for e in C)
word(g['word9'],n,A)
# Independently enumerate every possible C5 partition, then use the reader fan
# theorem (#1419) to reject tuples with two or more four-hue cycles.
E0=set(map(tuple,c['edges']));U=c['ports']
H={norm(w)for w in product(range(4),repeat=5)
   if all(w[i]!=w[j]for i,j in combinations(range(5),2)
          if tuple(sorted((U[i],U[j])))in E0)}
assert len(H)==10
target={T for T in product(H,repeat=3)if sum(len(set(a))==4 for a in T)<=1}
target={(T,i)for T in target
        for i in ([j for j,a in enumerate(T)if len(set(a))==4] or [-1,0,1,2])}
assert len(target)==len(W)==875
seen=set()
for s in W:
    w=list(map(int,s));word(w,n,A)
    marks=[i for i,v in enumerate((1,11,21))if w[v]==w[0]]
    assert len(marks)<=1
    seen.add((mode(w),marks[0] if marks else -1))
assert seen==target
N0=[{v if u==a else u for u,v in A if a in (u,v)}for a in range(n)]
def clique(S,k):
    while len(S)>=k:
        u=S.pop()
        if k==1 or clique(S&N0[u],k-1):return True
    return False
assert not clique(set(range(n)),8)
print('34/176 [90+86], 3 genuinely different exact cuts, all 875 refined fan modes lift.')
