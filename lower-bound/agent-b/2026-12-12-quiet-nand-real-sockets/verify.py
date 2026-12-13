"""A real spare readout supported by a mounted quiet NAND."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import verify_pages,edge
from exact import can_colour
D=json.loads(Path(__file__).with_name('graph.json').read_text())
K=lambda V:set(combinations(sorted(V),2))
base=D['host_source'];Q=D['quiet_nand'];F=set.union(*verify_pages(base));Y=set.union(*verify_pages(Q));P=verify_pages(D);G=set.union(*P)
assert base['n']==15 and len(F)==77 and Q['n']==14 and len(Y)==62
assert not any(0 in e for e in Q['pages'][0]) or not any(0 in e for e in Q['pages'][1])
assert not any(1 in e for e in Q['pages'][0]) or not any(1 in e for e in Q['pages'][1])
assert all(not any(0 in e for e in W) or not any(1 in e for e in W)for W in Q['pages'])
assert (0,2)in Y and (1,3)in Y
body=set(Q['body']);core=set(Q['anchor']);rim=list(Q['rim'])
assert len(body)==10 and len(core)==5 and len(set(rim))==5 and core|set(rim)==body
# The recorded rim list consists of the cyclic vertices in this input.
assert Y>=K(core)|{edge(v,u)for v,u in product(core,rim)}|{edge(rim[u],rim[(u+1)%5])for u in range(5)}
for b in body:
    for r in [(0,1),(2,3)]:assert any(edge(b,x)in Y for x in r)
M={int(k):v for k,v in D['label_map'].items()}
assert set(M)==set(range(14)) and len(set(M.values()))==14 and set(M.values())&set(range(15))=={6,7,14}
assert [M[x]for x in range(4)]==[14,6,7,15]
assert len(G)==139 and D['n']==26 and G==F|{edge(M[a],M[b])for a,b in Y}
P0=verify_pages(D['rephase']);R=P0[0]|P0[1]
assert list(map(len,P0))==[39,39] and R==F|{(7,14)} and {e for e in G if e[1]<15}==R
assert K(range(8))<=R
assert not can_colour(15,R,[],[],8)
assert {v for v in range(14)if (v,14)in F}=={0,1,2,3,4,5,9}
assert (9,10)in R and all(edge(v,x)in R for v,x in product((9,10),range(6)))
assert all(D['word9'][a]!=D['word9'][b]for a,b in G)
L=[tuple(p)for p in D['flag_pairs']];w={tuple(k):v for k,v in D['mode_words']}
assert L==[(9,14),(10,14),(6,14),(7,14),(7,15)]
assert set(w)=={(0,0,0,0,0),(0,0,0,0,1),(0,0,1,0,0),(0,1,0,0,0),(0,1,0,0,1),(0,1,1,0,0)}
for x,w0 in w.items():
    assert len(w0)==26 and all(0<=c<9 for c in w0)
    assert all(w0[a]!=w0[b]for a,b in G)
    assert tuple(int(w0[a]==w0[b])for a,b in L)==x
for x in product((0,1),repeat=len(L)):
    assert can_colour(26,G,L,x)==(x in w),x
print('native 15/78 actual 7–14 chord; native 26/139 true three-label NAND mount; all six modes')
