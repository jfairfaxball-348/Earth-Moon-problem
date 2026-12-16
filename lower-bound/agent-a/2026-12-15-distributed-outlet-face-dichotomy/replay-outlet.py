import json,sys
from itertools import combinations,product
from pathlib import Path
from collections import deque

def conn_cost(P,u,v):
    """Unit-capacity undirected edge cut, with a checked matching cut certificate."""
    W={a for e in P for a in e}|{u,v}
    R={a:{}for a in W}
    for a,b in P:R[a][b]=R[b][a]=1
    q=0
    while True:
        prev={u:None};L=[u]
        for a in L:
            for b,cap in R[a].items():
                if cap and b not in prev:prev[b]=a;L.append(b)
        if v not in prev:break
        a=v
        while a!=u:
            b=prev[a];R[b][a]-=1;R[a][b]+=1;a=b
        q+=1
    cut=[e for e in P if (e[0] in prev)!=(e[1] in prev)]
    assert q==len(cut)
    return q

def verify_rung(r,d):
    U=dict(r["to_target_map"])
    assert len(U)==len(set(U.values()))==24
    W=set(U.values()); E={tuple(e)for e in d["edges"]};F={tuple(e)for e in r["edges"]}
    assert {tuple(sorted((U[a],U[b])))for a,b in F}=={(a,b)for a,b in E if a in W and b in W}
    A=set(range(2))|{2}|{v for i in (0,1,5)for v in d['modules'][i]}
    B={2,3,4}|{v for i in (2,3,4)for v in d['modules'][i]}
    assert A==W and A&B=={2} and A|B==set(range(47))
    assert all(sum(a in G and b in G for a,b in E)==126 for G in [A,B])
    ar=[d['outputs'][i][2]for i in (0,1,5)];br=[d['outputs'][i][2]for i in (2,3,4)]
    assert {e for e in E if set(e)&(A-{2}) and set(e)&(B-{2})}=={tuple(sorted(e))for e in product(ar,br)}
    assert all(set(e)-{2} and tuple(sorted(e))not in E for T in (ar,br)for e in combinations([2]+T,2))
    x=next(a for a,b in U.items()if b==2)
    O=sorted(a for a,b in U.items()if b in ar)
    assert x==7 and O==[6,14,21]
    vals=[[conn_cost([tuple(e)for e in page if x not in e],a,b)for a,b in combinations(O,2)]for page in r['pages']]
    print('group-local shared anchor',x,'lane-2 outputs',O,'edge cut sizes for the three outlet pairs in each seed page',vals)
    assert min(map(min,vals))>=1
    # Enumerate the two-rectangle lemma on 3 x 3 using literal subsets.
    S=list(range(8));F=lambda a,b:{(i,j)for i in range(3) if a>>i&1 for j in range(3)if b>>j&1}
    for a,b,c,d in product(S,repeat=4):
        if len(F(a,b)|F(c,d))==9 and (a,b)!=(7,7) and (c,d)!=(7,7):
            assert a==c==7 or b==d==7

if __name__=='__main__':
    root=Path(sys.argv[1])
    verify_rung(*(json.loads((root/f).read_text())for f in ('group-rung.json','distributed-47.json')))
