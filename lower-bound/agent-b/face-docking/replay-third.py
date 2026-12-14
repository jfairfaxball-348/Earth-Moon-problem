"""Independent check of the third strict contact cut after page reownership."""
import json,sys
from pathlib import Path
from replay import strengthened,rotations,clique8
d=json.loads(Path(sys.argv[1]).read_text());a=d['base'];strengthened(a)
n=d['n'];b=a['host']['n'];E=set(map(tuple,d['edges']));T=set(map(tuple,a['edges']))
u,v,h=d['additional'];z=(u,v)
P=[set(map(tuple,p))for p in d['pages']]
assert 0<=u<b<=v<n and n==a['n'] and h in (0,1)
assert z not in T and E==T|{z} and z in P[h]
assert P[0]|P[1]==E and not P[0]&P[1] and len(E)==len(d['edges'])
assert not clique8(E,n)
for p,r in zip(P,d['rot']):rotations(p,r,n)
w=d['word9'];s=d['second_base_extension']
assert len(w)==len(s)==n and set(w)==set(s)==set(range(9))
assert all(w[i]!=w[j]for i,j in E) and all(s[i]!=s[j]for i,j in T)
assert s[:b]==d['second_old_word']
A,B=d['hall_failure'];assert len(set(B))<len(set(A))
for i in A:
    R={s[j]for j in range(b)if (j,b+i)in E}
    assert set(range(9))-R<=set(B)
print('third old word cut',n,len(E),list(map(len,P)),A,B,'full nine verified')
