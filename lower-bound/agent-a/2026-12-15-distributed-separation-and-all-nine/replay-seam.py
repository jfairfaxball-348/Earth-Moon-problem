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
 import sys
 d=json.loads(Path(sys.argv[1]).read_text());s=read('all-cross-seed.json')
 R,Q=chk(s)
 assert s['n']==d['n']==47 and s['word10']==d['word10']
 assert R==set(map(tuple,d['edges'])) and len(R)==261
 assert proper(s['word10'],47,R,10)
 T=[set()for _ in range(2)]
 for k,i in enumerate(((0,1,5),(2,3,4))):
  W={v for a in i for v in d['anchors'][a]+d['modules'][a]}
  C={d['outputs'][a][2]for a in i};T[k]=C
  for j,P in enumerate(Q):
   count=sum(a in W and b in W for a,b in P)
   N={a:set()for a in W-{2}}
   for a,b in P:
    if a in N and b in N:N[a].add(b);N[b].add(a)
   start={min(C)};F=list(start)
   for a in F:
    for b in N[a]-start:start.add(b);F.append(b)
   assert (C<=start)==(j==k)
   assert count==((62,56),(62,58))[k][j]
 cross={e(a,b)for a,b in product(*T)}
 assert len(cross)==9 and cross<=Q[0]|Q[1]
 assert list(map(len,Q))==[127,120] and [len(cross&p)for p in Q]==[3,6]
 print('47/261 unchanged; partial [127+120], nine literal comparisons, two outlet separations.')
if __name__=='__main__':main()
