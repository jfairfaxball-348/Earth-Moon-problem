"""Standard-library replay. One argument: replay-four-folds.py from #1406."""
import json,runpy,sys
from pathlib import Path
from itertools import combinations,product
root=Path(__file__).parent
def read(f):return json.loads((root/f).read_text())
faces=runpy.run_path(sys.argv[1])['faces']
def E(g):return {tuple(e)for e in g['edges']}
def e(a,b):return tuple(sorted((a,b)))
def verify(g):
 A=E(g);P=[{tuple(e)for e in p}for p in g['pages']]
 assert P[0]|P[1]==A and not P[0]&P[1]
 for p,r in zip(P,g['rot']):faces(g['n'],p,r)
 assert all(g['word9'][u]!=g['word9'][v]for u,v in A)
 return P
a=read('clear.json');aa=verify(a);H=a['ports'];B=sorted(set(range(11))-set(H));f=H[5];c=H[2]
A=E(a);assert len(A)==35 and list(map(len,aa))==[17,18]
s0=[i for i in B if e(i,f)in A];assert len(s0)==1;s=s0[0]
assert A=={e(u,v)for u,v in combinations(B,2)}|{e(u,v)for u,v in product(set(B)-{s},H[:5])}|{e(s,v)for v in H if v!=c}
assert len(H)==6 and len(set(H))==6 and a['n']==11
b=read('composite-clear.json');P=verify(b);m={int(i):j for i,j in b['m'].items()}
J=[m[i]for i in H];U=sorted(set(J)|set(H))
assert list(map(len,P))==[34,36] and b['n']==18 and len(U)==8
assert J==b['ports2'] and set(J)&set(H)=={3,5,7,9} and set(range(11))&set(m.values())==set(J)&set(H)
assert len(m)==len(set(m.values()))==11
assert P==[aa[i]|{e(m[u],m[v])for u,v in aa[i]}for i in range(2)] and not b['swap'] and b['transfer'] is None
assert any(all(e(u,v)in A for u,v in combinations(S,2))for S in combinations(range(11),6))
def canonical(w=()):
 if len(w)==len(U):yield dict(zip(U,w));return
 for h in range(max(w,default=-1)+2):yield from canonical(w+(h,))
def bad(R,w):return len({w[u]for u in R[:5]})==5 and w[R[2]]==w[R[5]]
counts=[0]*4
for w in canonical():
 counts[bad(H,w)+2*bad(J,w)]+=1
assert counts==[4066,37,37,0]
# Exact chromatic number six: four universal ports are each complete to a K5,
# and all ports may get one hue while each independent body receives five others.
for z,P0 in [(a,H),(b,U)]:
 w=[0 if i in P0 else -1 for i in range(z['n'])]
 for j,i in enumerate(B,1):w[i]=j
 if z is b:
    for j,i in enumerate(B,1):w[m[i]]=j
 assert set(w)==set(range(6)) and all(w[i]!=w[j]for i,j in E(z))
print('Native 11/35 and 18/70, exact six. Two composed Hall clauses exclude disjoint sets of 37 patterns; 4066 of 4140 extend.')
