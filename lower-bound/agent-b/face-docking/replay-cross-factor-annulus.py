"""Check the shared A/B chart, one real link and two-contact Hall limit."""
import itertools as it
import json
from pathlib import Path
import sys
from replay import rotations, clique8, check_chain

A,D=(json.loads(Path(f).read_text()) for f in sys.argv[1:])
H=A['predecessor']
for g,n,pages in ((H,44,[113,111]),(A,51,[137,130]),(D,51,[137,131])):
    P=[set(map(tuple,p))for p in g['pages']];E=set(map(tuple,g['edges']))
    assert g['n']==n and g['status']=='CONTROL' and list(map(len,P))==pages
    assert P[0]|P[1]==E and not P[0]&P[1] and len(E)==len(g['edges'])
    assert all(0<=u<v<n for u,v in E)
    for p,r in zip(P,g['rot']):rotations(p,r,n)
    assert not clique8(E,n)
    w=g['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
B=set(map(tuple,A['edges']));E=set(map(tuple,D['edges']))
F={z for z in B if z[1]<41}
check_chain({'blocks':D['donor_blocks']},F,41)
for h in (0,1):
    assert {tuple(z)for z in A['pages'][h]if z[1]<44}==set(map(tuple,H['pages'][h]))
    assert set(map(tuple,D['pages'][h]))==set(map(tuple,A['pages'][h]))|({(43,46)}if h else set())
assert E==B|{(43,46)} and set(D['link'])=={43,46}
V=list(range(44,51))
assert {z for z in B if z[0]>=44}==set(it.combinations(V,2))
degree={v:sum((u,v)in B for u in range(44))for v in V}
assert list(degree.values())==[3,2,5,2,3,3,4]
def floor(jobs):
    return sorted(9-degree[v]-jobs.count(v)for v in V)
def guaranteed(jobs):
    return all(c>=i for i,c in enumerate(floor(jobs),1))
for k in (0,1,2):
    bad=[j for j in it.combinations_with_replacement(V,k)if not guaranteed(j)]
    assert bad==([(45,47)]if k==2 else [])
s=D['same_tail'];assert len(s)==51 and s[43]==s[46] and all(s[u]!=s[v]for u,v in B)
def count(E,s):
    L=[set(range(9))-{s[u]for u in range(len(s))if (u,v)in E}for v in V]
    return sum(len(set(z))==7 for z in it.product(*L))
assert count(B,s[:44])==7182 and count(E,s[:44])==6206
assert count(B,H['blocked'])==4554
print('51/267 and 51/268; real comparison 43-46 cuts 976 extensions, but every 44-word survives one or two prescribed contact additions except the possible Hall pair 45,47.')
