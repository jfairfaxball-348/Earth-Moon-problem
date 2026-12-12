"""Check the actual three-slot returns, their exact modes, and the reserve."""
from itertools import combinations,product
from pathlib import Path
import json
from exact import can_colour
from rotation_replay import verify_pages,edge
K=lambda V:set(combinations(sorted(V),2))
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
def tests(d,F,w):
    assert len(w)==d['n'] and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
r=(10,11);a,b=r
d=D['local'];base=d['base'];p=verify_pages(d);q=verify_pages(base);F=p[0]|p[1];old=q[0]|q[1]
C=set(range(5));R=list(range(5,10));B=C|set(R)
assert old&K(B)==K(C)|{edge(a,b)for a,b in product(C,R)}|{edge(R[i],R[(i+1)%5])for i in range(5)}
A={u for u in B if edge(a,u)not in old};Bholes={u for u in B if edge(b,u)not in old}
assert A==set(base['holes'][0]) and Bholes==set(base['holes'][1]) and not A&Bholes
x,=A;u,v=d['guards'];right=set(d['right'])
assert right==Bholes-{u,v} and len(right)==3 and K(right)<=old
assert p==[q[0]|{r,edge(b,u),edge(b,v)},q[1]]
assert d['n']==12 and len(F)==57
slots=[edge(a,x)]+[edge(b,u)for u in sorted(right)]
assert slots==list(map(tuple,d['slots']))
expected={m for m in product((0,1),repeat=4)if any(m) and sum(m[1:])<=1}
assert {tuple(z)for z,w in d['tests']}==expected
assert expected=={m for m in product((0,1),repeat=4)if can_colour(12,F,slots,m)}
for z,w in d['tests']:
    tests(d,F,w);assert tuple(int(w[u]==w[v])for u,v in slots)==tuple(z)
tests(d,F-{r},d['pre']);assert d['pre'][a]==d['pre'][b]
print('local 12/57, literal three-slot return clique and all seven modes')
h=D['chart'];P=verify_pages(h);G=P[0]|P[1]
mps=[{int(u):v for u,v in M.items()}for M in h['maps']]
assert all(M[a]==0 and M[b]==1 for M in mps)
outputs=[M[x]for M in mps];assert outputs==h['outputs']
assert len(set().union(*(set(M.values())for M in mps)))==32
assert [{edge(M[u],M[v])for M in mps for u,v in p[j]}|(K(outputs)if j else set())for j in (0,1)]==P
L=[[edge(M[u],M[v])for u,v in slots]for M in mps]
expected={m for m in product(expected,repeat=3)if sum(x[0]for x in m)<=1}
assert len(expected)==135
assert {tuple(map(tuple,z))for z,w in h['tests']}==expected
for z,w in h['tests']:
    tests(h,G,w)
    assert tuple(tuple(int(w[u]==w[v])for u,v in S)for S in L)==tuple(map(tuple,z))
tests(h,G-{(0,1)},h['pre']);assert h['pre'][0]==h['pre'][1]
print('native 32/172: at least two of three disjoint actual triangles return anchor 1')
s=D['mounted'];U=verify_pages(s);J=verify_pages(s['host']);M={int(u):v for u,v in s['place'].items()}
assert len(set(M.values()))==32
assert [M[0],M[1]]==s['anchor']
assert U==[J[j]|{edge(M[u],M[v])for u,v in P[j^s['book_flip']]}for j in (0,1)]
F=U[0]|U[1];r=tuple(s['anchor'])
tests(s,F,s['word9']);tests(s,F-{r},s['pre']);assert s['pre'][r[0]]==s['pre'][r[1]]
print('sparse 60/326 mount with real closing edge and both proper nine-words')
