"""Check six pinned hues and the complete conditional two-site return table."""
from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import verify_pages,edge
A=json.loads(Path(__file__).with_name('graphs.json').read_text())
def K(U):return set(combinations(sorted(U),2))
V=set(range(10));C=set(range(5));R=set(range(5,10));a,b,x=11,10,12
H=K(C)|{edge(u,v)for u,v in product(C,R)}|{edge(u,5+(u-4)%5)for u in R}
assert len(A)==2
for d in A:
    P=verify_pages(d);F=P[0]|P[1];forbidden=[{v for v in V if edge(u,v)not in F}for u in (a,x)]
    assert d['n']==13 and len(F)==65 and F&K(V)==H
    assert {edge(b,u)for u in V|{a,x}}<=F and edge(a,x)not in F
    L,R0=forbidden
    assert L&C=={3} and R0&C=={4} and not L&R0 and L|R0==V-{0,1,2}
    short,long=sorted([L&R,R0&R],key=len)
    assert short=={7,8} and long=={5,6,9}
    t=a if len(L&R)==3 else x
    # H needs eight (five clique colours disjoint from an odd cycle's
    # three). Universal b makes rank nine. Shared a=x would exclude a
    # second distinct hue from H; the split contacts cover H.
    assert d['pins']==[a,b,x,0,1,2]
    assert K(d['pins'])-{edge(a,x)}<=F
    w=d['word9'];assert len(w)==13 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
    D={}
    # Normalise the actual K6 of H plus b: old clique 0..4, b=5.
    for rim in product(range(6,9),repeat=5):
        if any(rim[i]==rim[(i+1)%5]for i in range(5)):continue
        for u,v in product(range(9),repeat=2):
            w=list(range(5))+list(rim)+[5,u,v]
            if any(w[j]==w[k]for j,k in F):continue
            assert len({w[u]for u in d['pins']})==6
            m=(int(w[a]==w[3]),int(w[x]==w[4]),int(w[t]==w[6]==w[9]))
            D[m]=w
    expected={(0,0,1),(0,1,0),(1,0,0),(1,1,0)}|({(1,0,1)}if t==x else {(0,1,1)})
    assert set(D)==expected
    print('13/65 six distinct actual pin hues; exact five modes for side',t,sorted(D))
