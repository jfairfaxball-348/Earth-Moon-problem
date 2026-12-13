"""Portable checks of actual native implications and equivalences."""
import json
from pathlib import Path
from itertools import combinations,product
from rotcheck import planar_rotation,e
P=Path(__file__).parent
D=json.loads((P/'cert.json').read_text())
def K(U):return {e(a,b)for a,b in combinations(sorted(U),2)}
def read(d):
 n=d['n'];Q=[set(map(tuple,q))for q in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 return Q,set.union(*Q)
def word(w,L,z,E,n):
 assert len(w)==n and all(0<=c<9 for c in w) and all(w[a]!=w[b]for a,b in E)
 assert ''.join(str(int(w[u]==w[v]))for u,v in L)==z
A=[]
for d in D['arrows']:
 Q,E=read(d);n=d['n'];L=d['flags'];assert n==11 and len(E)==44
 x,y=L[0];z=list(map(tuple,L))[2]
 a=next(u for u in L[1]if u not in (x,y));b=next(u for u in (x,y)if u in L[1]);c=next(u for u in (x,y)if u!=b)
 charge=tuple(d['charged_edge']);h=d['charged_page']
 assert charge==e(a,c) and charge in Q[h]
 assert {tuple(e)for e in d['base_pages'][h]}==Q[h]-{charge}
 assert all(c not in f for f in Q[h]-{charge})
 R0=set(range(n))-{x,y}
 assert E&K(R0)==K(R0)-{z}
 F={u:(d['fold']if u==10 else u)for u in range(n)}
 assert {e(F[u],F[v])for u,v in E}==K(range(10))-{z}
 # If the aliases match, the only missing edge in the quotient must
 # match too. The physical charge forbids the middle matched case.
 assert set(d['words'])=={'000','001','010','011','101'}
 for k,w in d['words'].items():word(w,L,k,E,n)
 A.append(E)
assert len(A)==8
for d in D['iff']:
 Q,E=read(d);n=d['n'];S=d['shared'];B,C=d['arms'];t=len(S)
 assert (n,len(E),t)in ((13,66,5),(14,72,4))
 assert set(d['modes'])=={'00','11'}
 F=set();maps=[]
 for j,M in d['maps']:
  assert len(M)==11 and len(set(M))==11
  F|={e(M[u],M[v])for u,v in A[j]};maps.append(M)
 assert F==E and set(maps[0])&set(maps[1])==set(S)|{0,1,2,3}
 assert {e(u,v)for u in S for v in range(n)if u!=v}<=E
 assert K(B)|K(C)|{e(i,j)for i in B for j in (2,3)}|{e(i,j)for i in C for j in (0,1)}|{(0,2),(1,3)}<=E
 assert all(sum(e(u,j)in E for j in (0,1))==1 for u in B)
 assert all(sum(e(u,j)in E for j in (2,3))==1 for u in C)
 assert len(B)==len(C)==7-t
 # Mixed flag modes make one private clique see three distinct hues.
 # Both flags together true still expose two hues on each private
 # clique, hence at least t+2+(7-t)=9. Both false needs nine as well.
 for k,w in d['modes'].items():word(w,[(0,1),(2,3)],k,E,n)
 print(f'{n}/{len(E)} exactly-nine native equivalence, {t} additional actual shared old sites.')
q=D['quiet_veto'];L=q['flags'];n=q['n'];Q,E=read(q)
assert n==12 and len(E)==44
a,b=q['quiet']
assert all(b not in e for e in Q[0])and all(a not in e for e in Q[1])
F={u:u for u in range(n)}
F[10]=L[0][0];F[11]=L[1][0]
z=e(F[L[2][0]],F[L[2][1]])
assert {e(F[u],F[v])for u,v in E}==K(range(10))-{z}
assert set(q['words'])=={'000','001','010','011','100','101','111'}
for k,w in q['words'].items():word(w,L,k,E,n)
print('Eight 11/44 arrows and 12/44 conditional veto with quiet alias independently verified.')
