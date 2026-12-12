"""Check literal input edges, genuine socket rotations and exact eight-port veto."""
from pathlib import Path
from itertools import combinations
import json
from rotation_replay import edge,verify_pages
A=json.loads(Path(__file__).with_name('certificate.json').read_text())
V=set(range(15));U=set(range(9,15));O=set(range(8));P=verify_pages(A);F=P[0]|P[1]
assert len(F)==51 and (0,1)in P[0] and (2,3)in P[1]
def faces(R):
    L={(u,v)for u,S in enumerate(R)for v in S};out=[]
    while L:
        st=u,v=min(L);S=[]
        while (u,v)in L:
            L.remove((u,v));S.append(u);u,v=v,R[v][(R[v].index(u)-1)%len(R[v])]
        assert (u,v)==st;out.append(tuple(S))
    return out
for h,cy in enumerate(A['shell']):
    assert len(cy)==6 and len(set(cy))==6 and not U&set(cy)
    E={edge(u,v)for u,v in zip(cy,cy[1:]+cy[:1])};assert E<=P[h]
    Q=P[h]|{(v,15)for v in cy};r=A['socket_rot'][h]
    assert verify_pages(dict(n=16,pages=[sorted(Q),[]],rot=[r,[[]for _ in range(16)]]))[0]==Q
    assert {frozenset(t)for t in faces(r)if 15 in t}=={frozenset([15,u,v])for u,v in E}
for k in ['word9','before']:
    w=A[k];assert len(w)==15 and min(w)>=0 and max(w)<9
    R=F if k=='word9'else F-{tuple(A['held'])}
    assert all(w[u]!=w[v]for u,v in R)
g=tuple(A['held']);assert g in P[A['held_page']] and A['before'][g[0]]==A['before'][g[1]]
assert set(combinations(sorted(U),2))<=F
assert sum(8 in e for e in F)==2 and all(v<9 for u,v in F if 8 in (u,v))
N=[{u for u in O if (u,v)in F}for v in sorted(U)]
assert all(len(q)==4 for q in N)
def part(n,w=()):
    if not n:yield w
    else:
        for c in range(max(w,default=-1)+2):yield from part(n-1,w+(c,))
ok=bad=0;mat=[]
for w in part(8):
    if any(w[u]==w[v]for u,v in F if v in O):continue
    ok+=1
    C=[{w[u]for u in Q}for Q in N]
    veto=all(len(R)==4 and R==C[0]for R in C)
    wanted=(w[0]==w[2] and w[1]==w[3] and w[4]==w[5] and w[6]==w[7] and len({w[0],w[1],w[4],w[6]})==4)
    assert veto==wanted
    if veto:bad+=1;mat.append(w)
assert bad==1
print('native 15/51: exact guarded directed alignment veto,',ok,'legal normalized words,',bad,'lost')
