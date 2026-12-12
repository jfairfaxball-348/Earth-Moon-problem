"""Exact projection of reciprocal quiet-input joins."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import verify_pages,edge
from exact import can_colour
K=lambda u:set(combinations(sorted(u),2))
D=json.loads(Path(__file__).with_name('reciprocal.json').read_text())
for d in D:
 G=set.union(*verify_pages(d));a=d['or3'];b=d['nand'];A=set.union(*verify_pages(a));B=set.union(*verify_pages(b))
 assert (a['n'],len(A),b['n'],len(B))==(10,42,14,62)
 assert A==K(range(10))-{(0,5),(1,6),(2,7)}
 assert all(not any(2 in e for e in P) or not any(7 in e for e in P)for P in a['pages'])
 assert all(not any(0 in e for e in P) or not any(1 in e for e in P)for P in b['pages'])
 H=set(b['anchor']);J=list(b['rim']);I=set(b['body'])
 assert len(H)==len(set(J))==5 and H|set(J)==I and len(I)==10
 assert K(H)|{edge(u,v)for u,v in product(H,J)}|{edge(J[i],J[(i+1)%5])for i in range(5)}<=B
 assert {(0,2),(1,3)}<=B
 for v in I:
    assert any(edge(v,k)in B for k in (0,1)) and any(edge(v,k)in B for k in (2,3))
 m={int(x):y for x,y in d['label_map'].items()}
 assert set(m)==set(range(14)) and len(set(m.values()))==14
 assert G==A|{edge(m[u],m[v])for u,v in B}
 shared=set(m.values())&set(range(10));L=list(map(tuple,d['flags']))
 assert L[0]==edge(m[0],m[1]) and L[1]==edge(m[2],m[3])==(2,7)
 assert set(L)=={(0,5),(1,6),(2,7)}
 assert shared==set().union(*(set(z)for z in L[:2]))|({8}if d['n']==19 else set())
 assert (d['n'],len(G))in {(19,100),(20,102)}
 word={tuple(k):v for k,v in d['mode_words']}
 assert set(word)=={(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1)}
 for flags,v in word.items():
    assert len(v)==d['n'] and all(0<=c<9 for c in v)
    assert all(v[u]!=v[w]for u,w in G) and tuple(int(v[u]==v[w])for u,w in L)==flags
 for k in product((0,1),repeat=3):
    assert can_colour(d['n'],G,L,k)==(k in word),k
 assert not can_colour(d['n'],G,[],[],8)
 print(d['n'],len(G),'opposite quiet input ports; true shared roots',len(shared),'exact ordinary-nine modes',sorted(word),'eight-colourable',can_colour(d['n'],G,[],[],8))
