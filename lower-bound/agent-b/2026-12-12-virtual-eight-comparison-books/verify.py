"""Literal replay for a native virtual palette, a native shared base and exact ten beyond it."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import base64,json,zlib
from kuratowski_replay import edge,kuratowski
from rotation_replay import verify_pages

D=Path(__file__).resolve().parent
d=json.loads((D/'certificates.json').read_text())
B=json.loads(zlib.decompress(base64.b64decode(d['packed'])))
def E(a):return {edge(*f) for f in a}
def K(A):return set(combinations(sorted(A),2))
def word(X,w,n,k):
    assert len(w)==n and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in X)
def connected(X,V,s):
    A={s}
    while True:
        Q=A|{u for f in X if set(f)<=V and A&set(f)for u in f}
        if Q==A:return A==V
        A=Q

p=B['panel'];P=verify_pages(p);H=E(p['edges']);assert P[0]|P[1]==H and len(H)==98
word(H,p['word9'],19,9)
old=set(range(11));hub={u for u in old if all(edge(u,v) in H for v in old-{u})}
rim=old-hub
assert len(hub)==6 and len(rim)==5
assert all(sum(edge(u,v)in H for v in rim-{u})==2 for u in rim)
U=set(p['mark']);a,b=p['roots'];tips=set(p['tails'])
assert len(U)==8 and K(U)-H=={(11,12)}
assert all((u,11)in H or (u,12)in H for u in old)
assert (a,b)in P[0] and {u for u in U if edge(a,u)in H}=={u for u in U if edge(b,u)in H}==U-tips
W=P[1]|{(a,b)}
assert verify_pages(dict(n=19,pages=[sorted(W),[]],rot=[p['shadow1'],[[]for _ in range(19)]]))==[W,set()]
print('19/98 biplanar exact-nine repeated-root panel; eight forced distinct hues, not a literal K8.')
t=B['target'];base=t['native_base'];Q=verify_pages(base)
M=[dict(q)for q in base['tile_maps']]
assert len(M)==5 and base['n']==87
for j in (0,1):
    expect={edge(q[u],q[v])for q in M for u,v in P[j]}
    assert Q[j]==expect
roots={0,1};N=Counter(u for q in M for u in q.values())
for q in M:
    assert set(q)==set(range(19)) and len(set(q.values()))==19 and {q[a],q[b]}==roots
    assert all(N[q[u]]==(5 if u in (a,b) else 1)for u in q)
G=E(base['edges']);assert Q[0]|Q[1]==G and len(G)==486
word(G,base['word9'],87,9)
cross={edge(M[i][u],M[j][u])for i,j in combinations(range(5),2)for u in tips}
A=E(t['edges']);assert cross==E(t['cross']) and len(A)==506 and A==G|cross
word(A,t['word10'],87,10)
print('87/486 native exact-nine shared base; 87/506 exact-ten two-track target has no full split certificate.')

V=set(range(19))-{a,b}
for h in range(2):
    assert connected(P[h],V,min(V))
    assert all(any(u in f and set(f)&V for f in P[h])for u in (a,b))
pairs=set()
for h,u,row in B['stock_cuts']:
    C=E(row)
    assert C<=P[h]|{(a,19),(b,19),(u,19)} and kuratowski(C)
    pairs.add((h,u))
assert pairs=={(h,u)for h in range(2)for u in tips}
print('Four literal obstructions exclude all individual track comparisons in the fixed stock edge sets.')

X=B['receiver_only'];r=X['template'];Q=verify_pages(r)
L=r['labels'];m={v:i for i,v in enumerate(L)}
assert {edge(L[u],L[v])for u,v in Q[0]|Q[1]}=={f for f in H if set(f)<=set(L)}
assert len(Q[0]|Q[1])==40 and set(L)==U|{a,b}
ghost=Q[1]|{edge(m[a],m[b])}|{(m[z],10)for z in (a,b,13)}
assert verify_pages(dict(n=11,pages=[sorted(ghost),[]],rot=[r['ghost1'],[[]for _ in range(11)]]))==[ghost,set()]
k=X['mounted'];G=verify_pages(k);C=[dict(w)for w in k['maps']]
assert set(C[0].values())&set(C[1].values())=={C[0][m[a]],C[0][m[b]]}
f=edge(C[0][m[13]],C[1][m[13]])
assert f==tuple(k['compare'])
for h in (0,1):
    assert G[h]=={edge(L[u],L[v])for L in C for u,v in Q[h]}|({f}if h==1 else set())
assert k['n']==18 and len(G[0]|G[1])==80
print('Receiver-only geometry: one physical comparison on a true two-root 18/80 mount.')

# Every edge-deleted word covers its whole orbit under the displayed tile
# permutations; the common root edge is fixed and the two tracks stay separate.
RR={edge(*f):w for f,w in B['critical']}
fixed=edge(M[0][a],M[0][b])
rep={fixed}|{edge(M[0][u],M[0][v])for u,v in H}
for u in tips:
    track={edge(M[i][u],M[j][u])for i,j in combinations(range(5),2)}
    k,=set(RR)&track
    rep.add(k)
assert set(RR)==rep and len(rep)==100
for f,w in RR.items():
    assert f in A and w[f[0]]==w[f[1]]
    word(A-{f},w,87,9)
assert all(sum(u in f for f in A)>=9 for u in range(87))
print('87/506 is edge-critical: 100 explicit nine-words, covering all 506 edges by label symmetry.')
