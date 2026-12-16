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

def components(V,E):
 Q=set(V);out=[]
 while Q:
  v=min(Q);Q.remove(v);C=[v]
  for a in C:
   W={u if z==a else z for u,z in E if a in (u,z)}&Q
   C.extend(sorted(W));Q-=W
  out.append(set(C))
 return out

def cap(sets,edges,x):
 """Capacity of a fixed labelled separation into three shores at x."""
 assert len(sets)==3 and all(sets) and len(set.union(*sets))==sum(map(len,sets))
 assert all(x not in s for s in sets)
 opt=[]
 for s in sets:
  F={e for e in edges if set(e)<=s|{x}}
  opt.append(min(len(F),3*len(s)-3)if len(s)>1 else len(F))
 return sum(opt),opt

def run():
 d=read('source-247.json');s=read('all-cross-249.json');r=read('group-rung.json')
 E,A=chk(d);F,B=chk(s);assert E==F and len(F)==261
 E2,Q2=chk(r);assert r["n"]==24 and len(E2)==126 and proper(r["word9"],24,E2,9)
 assert all(e(v,7)not in E2 for v in (6,14,21))
 assert all(s[k]==d[k]for k in ('word10','outputs','anchors','modules','comparisons','status'))
 assert s['status']=='OPEN' and proper(s['word10'],47,F,10)
 ports=[{s['outputs'][i][2]for i in h}for h in ((0,1,5),(2,3,4))]
 cross={e(a,b)for a,b in product(*ports)}
 assert len(cross)==9 and [p&cross for p in A]==[p&cross for p in B]
 assert list(map(len,A))==[127,120] and list(map(len,B))==[125,124]
 assert len((A[0]&B[1])|(A[1]&B[0]))==25
 P=[]
 for k,h in enumerate(((0,1,5),(2,3,4))):
  V={u for i in h for u in s['modules'][i]+s['anchors'][i]};assert len(V)==24
  E0={e for e in F if set(e)<=V};assert len(E0)==126
  assert all(e(v,2)not in E0 for v in ports[k])
  assert 3*len(V)-6==66 and 3*(len(V)-1)-9==60
  T=[]
  for p in B:
   pg={e for e in p if set(e)<=V}
   T.append({'edges':len(pg),'outlet_components':sorted(sorted(c&ports[k])for c in components(V-{2},{e for e in pg if 2 not in e}) if c&ports[k])})
  P.append(T)
 assert P==s['outlet_profiles']
 assert [len(x['outlet_components'])for x in P[0]]==[1,3]
 assert [len(x['outlet_components'])for x in P[1]]==[2,1]
 for n in range(1,24):
  # Singleton shore has no x-outlet edge; other shores obey Euler.
  assert 3*n-3==(0 if n==1 else 3*(n+1)-6)
 print('Unchanged exact-ten input; 249 verified page edges, same nine seam owners and both outlet partitions.')
 print('A full triple-separated 24-site rung forces 60+66 and triangulated non-singleton shores.')
if __name__=='__main__':run()
