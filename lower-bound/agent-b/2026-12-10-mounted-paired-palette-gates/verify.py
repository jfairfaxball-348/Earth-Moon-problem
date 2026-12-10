"""Replay two planar layers, ordinary nine, and genuine paired NAND receivers."""
from itertools import combinations
from pathlib import Path
import json
from rotation_replay import verify_pages, edge
p=Path(__file__).with_name('certificate.json')
for d in json.loads(p.read_text()):
    n=d['n']
    E=verify_pages(d)
    w=d['word9']
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v] for u,v in E)
    for start,(x,y,a,b) in d['gates']:
        assert max(x,y,a,b)<start
        assert len({x,y,a,b})==4 and edge(a,b) in E
        receiver=list(range(start,start+8))
        assert max(receiver)<n and all(edge(i,j) in E for i,j in combinations(receiver,2))
        types=set()
        for i in receiver:
            pair0=[p for p,v in enumerate((x,a)) if edge(i,v) in E]
            pair1=[p for p,v in enumerate((y,b)) if edge(i,v) in E]
            assert len(pair0)==len(pair1)==1
            types.add((pair0[0],pair1[0]))
        assert {(0,0),(0,1),(1,0)}<=types
        assert not(w[x]==w[a] and w[y]==w[b])
    print(n,len(E),'actual mounted NANDs',len(d['gates']),'proper nine')
