"""Check literal A/B signed clauses using only the standard library."""
import json,base64,gzip
from pathlib import Path
from itertools import combinations,product
from rotcheck import planar_rotation,e
D=json.loads(gzip.decompress(base64.b64decode((Path(__file__).parent/'pairs.b64').read_bytes())))
def pages(d):
 Q=[set(map(tuple,p))for p in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(d['n'],p,r)
 return Q
def K(V):return {e(x,y)for x,y in combinations(sorted(V),2)}
def join(A,B):return {e(a,b)for a,b in product(A,B)}
def image(E,f):return {e(f[x],f[y])for x,y in E}
M={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
assert not any(all(w[x]!=w[y]for x,y in M)for w in product(range(3),repeat=7))
A=range(6);B=range(6,13);R=K(A)|join(A,B)|{e(6+x,6+y)for x,y in M}
t={}
for d in D['tiles']:
 P=pages(d);assert d['n']==13
 F=set.union(*P);L=list(map(tuple,d['flags']));s=tuple(d['slot'])
 assert len(F)==65 and not F&set(L+[s]) and F|set(L+[s])==R
 t[d['tag']]=d,P
# In the negative tile, fold its two match flags only as a colouring
# inference. The exact quotient is the six-hue near-clique plus a 3-hue rim.
d=D['negative'];N=pages(d);E=set.union(*N);L=list(map(tuple,d['flags']));u,v=d['slot']
assert d['n']==14 and len(E)==60
f={i:i for i in range(14)}
for x,y in L:f[y]=x
V=set(f.values());F=image(E,f);H={x for x in V if sum(x in q for q in F)==11}
assert len(V)==12 and len(H)==5 and {u,v}.isdisjoint(H)
Q=H|{u,v};Z=V-Q
assert join(Q,Z)<=F and F&K(Q)==K(Q)-{e(u,v)}
R0=F&K(Z);assert len(Z)==len(R0)==5 and all(sum(x in t for t in R0)==2 for x in Z)
assert u in Q and v in Q
for c in D['charts']:
 P=pages(c);assert c['n']==26 and list(map(len,P))==[63,63]
 a,A=t[c['tag']];x,y=a['slot'];J={int(i):z for i,z in c['negative_map'].items()}
 assert len(set(J.values()))==14 and set(J.values())&set(range(13))=={y} and J[u]==y
 assert c['flip']==(a['slot_page']!=d['restored_page'])
 g=e(x,J[v]);assert tuple(c['bridge'])==g
 assert P==[A[i]|image(N[i^c['flip']],J)|({g}if i==a['slot_page']else set())for i in (0,1)]
 E0=set.union(*P);L0=list(map(tuple,a['flags']))+[e(J[i],J[j])for i,j in L]
 assert list(map(tuple,c['flags']))==L0
 expected={''.join(map(str,z))for z in product((0,1),repeat=4)}-{'0011'}
 assert set(c['words'])==expected
 for b,w in c['words'].items():
  assert len(w)==26 and all(0<=z<9 for z in w) and all(w[i]!=w[j]for i,j in E0)
  assert ''.join(str(int(w[i]==w[j]))for i,j in L0)==b
 # In 0011 the positive slot endpoints must agree, else its
 # three missing edges restore the 6+4 join. The negative slot
 # endpoints must agree by the 6+3 quotient. The bridge forbids both.
 print(c['tag'],'native 26/126',len(expected),'signed boundary states')
assert len(D['charts'])==4
