import json
from itertools import combinations,product
from pathlib import Path

def read(f):return json.loads(Path(__file__).with_name(f).read_text())
def e(a,b):return tuple(sorted((a,b)))
def proper(w,n,E,k):return len(w)==n and set(w)==set(range(k)) and all(w[a]!=w[b]for a,b in E)
def chk(D):
 n=D['n'];E=set(map(tuple,D['edges']));Q=[set(map(tuple,p))for p in D['pages']]
 assert len(E)==len(D['edges']) and all(0<=u<v<n for u,v in E)
 assert len(Q)==len(D['rot'])==2 and not Q[0]&Q[1] and Q[0]|Q[1]<=E
 assert set(map(tuple,D['missing']))==E-Q[0]-Q[1]
 for p,R in zip(Q,D['rot']):
  assert len(R)==n and all(len(set(row))==len(row)for row in R)
  F={(u,v)for u,row in enumerate(R)for v in row}
  assert F=={f for u,v in p for f in [(u,v),(v,u)]}
  todo=set(range(n))
  while todo:
   C=[min(todo)];todo.remove(C[0])
   for u in C:
    for v in R[u]:
     if v in todo:todo.remove(v);C.append(v)
   P={(u,v)for u in C for v in R[u]}; m=len(P)//2; f=not P
   while P:
    u,v=z=min(P);f+=1
    while (u,v) in P:
     P.remove((u,v));u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
    assert (u,v)==z
   assert len(C)-m+f==2
 return E,Q

def main():
 d=read('distributed-47.json');r=read('group-rung.json')
 E,Q=chk(d);F,P=chk(r)
 assert d['n']==47 and d['status']=='OPEN' and len(E)==261
 assert r['n']==24 and r['status']=='CONTROL' and len(F)==126
 assert list(map(len,Q))==[124,124] and list(map(len,P))==[62,62]
 assert proper(d['word10'],47,E,10) and proper(r['word9'],24,F,9)
 L=d['anchors'];V=d['modules'];groups=((0,1,5),(2,3,4))
 C=[(i,j,k)for g in groups for i,j in combinations(g,2)for k in (0,1)]
 C +=[(i,j,2)for i,j in product(*groups)]
 assert [list(t)for t in C]==d['comparisons']
 assert L==[( [0,1,2] if i in groups[0] else [3,4,2])for i in range(6)]
 assert V==[list(range(5+7*i,12+7*i))for i in range(6)]
 B={e(V[i][k],V[j][k])for i,j,k in C}
 for a,v in zip(L,V):
  B|=set(combinations(sorted(a+v),2))-{e(x,y)for x,y in zip(a,v)}
 assert E==B
 assert all(any(s[i]==s[j]==k for i,j,k in C)for s in product(range(3),repeat=6))
 assert all(any(s[i]==s[j]==k for i,j,k in C if i in groups[0] and j in groups[0]) for s in product((0,1),repeat=3) for s in [dict(zip(groups[0],s))])
 U=dict(r['to_target_map']); W=set(U.values()); assert len(U)==len(W)==24
 assert {e(U[a],U[b])for a,b in F}=={(a,b)for a,b in E if a in W and b in W}
 assert all({e(U[a],U[b])for a,b in p}<=q for p,q in zip(P,Q))
 print('24/126 exact-nine rung, 124 routed; 47/261 exact-ten OPEN, 248 routed; all literal rotations replayed.')

if __name__=='__main__':main()
