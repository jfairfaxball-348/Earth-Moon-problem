"""Check a genuine common-root inequality, not an identified signal."""
from pathlib import Path
from itertools import product
import json
from rotation_replay import verify_pages,edge
from exact import can_colour
for d in json.loads(Path(__file__).with_name('rooted.json').read_text()):
    F=set.union(*verify_pages(d));a=d['source'];A=set.union(*verify_pages(a))
    M={int(u):v for u,v in d['map'].items()};s,t=d['fold'];r=d['root'];x,y=d['output']
    assert set(M)==set(range(14)) and set(M.values())==set(range(13)) and M[s]==M[t]==r
    assert (d['n'],len(F))==(13,62) and F=={edge(M[u],M[v])for u,v in A}
    assert edge(r,x)in F and edge(r,y)in F and edge(x,y)not in F
    w=d['word9'];assert len(w)==13 and all(0<=b<9 for b in w)and all(w[u]!=w[v]for u,v in F)
    assert not can_colour(13,F,[(x,y)],(1,))
    for u,h in d['isolates']:assert not any(u in e for e in d['pages'][h])
    print('native rooted inequality',d['n'],len(F),'actual isolated ends',d['isolates'])
