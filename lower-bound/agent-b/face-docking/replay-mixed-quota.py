"""Replay all eight projected block signatures of a mixed exterior."""
import json
import sys
from itertools import product
from pathlib import Path
from replay import rotations, clique8, check_chain

def chart(d):
    n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
    assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
    assert len(P)==len(d['rot'])==2 and P[0]|P[1]==E and not P[0]&P[1]
    for p,r in zip(P,d['rot']):rotations(p,r,n)
    assert not clique8(E,n)
    w=d['word9'];assert d['status']=='CONTROL' and len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    return E

d=json.loads(Path(sys.argv[1]).read_text())
H=chart(d['base_board']);Q=chart(d['quota_source']);E=chart(d)
assert len(H)==150 and len(Q)==185 and len(E)==203 and d['n']==37
assert {z for z in E if z[1]<31}==H
donor=json.loads(Path(__file__).with_name('native-triangle.json').read_text())['host']
B=set(map(tuple,donor['edges']));check_chain(donor,B,31);assert B<=H
T=[{u for u in range(31)if (u,v)in E}for v in (35,36)]
assert T==list(map(set,d['singleton_taps'])) and list(map(len,T))==[9,9]
assert E==Q|{(u,v)for r,v in enumerate((35,36))for u in T[r]}
A=[{u for u in range(31)if (u,v)in Q}for v in range(31,35)]
C={(u-31,v-31)for u,v in Q if u>=31}
assert C=={(0,1),(1,2),(1,3)} and all(len(x)==8 for x in A)
K=set(range(9))
assert set(d['signatures'])==set(format(i,'03b')for i in range(8))
for code,w in sorted(d['signatures'].items()):
    assert len(w)==31 and set(w)==K and all(w[u]!=w[v]for u,v in H)
    L=[K-{w[u]for u in x}for x in A]
    s=sum(all(z[u]!=z[v]for u,v in C)for z in product(*L))
    r=[9-len({w[u]for u in x})for x in T]
    assert code==''.join(str(int(not q))for q in [s,*r])
    print(code,s,*r)
print('37/203; 103+100 layered edges; all 8 signatures; exactly nine')
