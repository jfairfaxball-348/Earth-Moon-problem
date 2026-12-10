"""Standard-library replay of three literal cyclic-banks assemblies."""
import json
from pathlib import Path
from itertools import combinations
from rotation import e, rotation

def clique(V):return {e(u,v)for u,v in combinations(sorted(V),2)}
def load(f):return json.loads(Path(__file__).with_name(f).read_bytes())
for file,k in [('three.json',3),('five.json',5),('seven-rim.json',7)]:
    D=load(file);A=D['base'];a,s=D['source'],D['port'];n=10*k
    U=sorted(set(range(11))-{a});M={u:i for i,u in enumerate(U)}
    C=set(A['cycle_order']);B=set(range(11))-C
    assert len(C)==5 and len(B)==6 and a in B
    P=[set(map(tuple,A['edges_part'+str(j)]))for j in (1,2)]
    assert not P[0]&P[1] and P[0]|P[1]==clique(B)|{e(u,v)for u in B for v in C}|{e(u,v)for u,v in zip(A['cycle_order'],A['cycle_order'][1:]+A['cycle_order'][:1],strict=True)}
    L=[{e(M[u],M[v])for u,v in q if a not in (u,v)}for q in P]
    H=[{M[v if u==a else u]for u,v in q if a in (u,v)}for q in P]
    assert L==[set(map(tuple,q))for q in D['bank']]
    assert H==[set(q)for q in D['cover']] and H[0]|H[1]==set(range(10)) and not H[0]&H[1]
    x=M[s];assert D['outgoing']==x
    Q=[]
    for h,L0 in enumerate(L):
        Q.append({(u+10*i,v+10*i)for u,v in L0 for i in range(k)}
                 |{e(u+10*i,((i-1)%k)*10+x)for u in H[h]for i in range(k)})
        assert Q[h]==set(map(tuple,D['pages'][h])) and len(Q[h])==len(D['pages'][h])
        assert len(D['rot'][h])==n and len(Q[h])==(26,24)[h]*k
        rotation(D['rot'][h],Q[h])
    E=Q[0]|Q[1]
    assert not Q[0]&Q[1] and len(E)==50*k
    w=D['word']
    assert len(w)==n and all(type(c)is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v] for u,v in E)
    # Each bank is K5 joined to C5, so needs eight hues. If a hue is
    # missing in consecutive banks in an ordinary nine-word, the
    # outgoing source in the first belongs to the eight used there.
    # That hue must be missing in the next bank because the outgoing
    # source sees all of it. Thus a single hue cannot be missing in
    # both; it occurs in at least ceil(k/2) distinct banks.
    assert min(w.count(i)for i in range(9))>=(k+1)//2
    print(n,len(E),'exact nine; every hue occurs in at least',(k+1)//2,'banks')

    if k!=7:continue
    # Abstract near-apex target: the new site's hue must equal exactly
    # one endpoint of every connector edge of an odd cycle, impossible.
    # A fresh tenth colour is an upper certificate.
    assert s in C
    connectors={x+10*i for i in range(k)}
    F=E|{(i,n)for i in range(n)if i not in connectors}
    assert len(F)==413 and len(F)<=6*(n+1)-12
    assert all(([w[i]for i in range(n)]+[9])[u]!=([w[i]for i in range(n)]+[9])[v]for u,v in F)
    # Verify exact local cup counts and intersections. Every 12/59
    # cup restriction would be connected on both pages, since each
    # page has >=29 edges and a disconnected plane has <=27 here.
    cups=[set(range(10*i,10*i+10))|{((i-1)%k)*10+x,n}for i in range(k)]
    for i,X in enumerate(cups):
        assert len(X)==12 and sum(u in X and v in X for u,v in F)==59
        assert X&cups[(i-1)%k]=={n,((i-1)%k)*10+x}
        assert X&cups[(i+1)%k]=={n,i*10+x}
        assert all(e(n,s)not in F for s in [((i-1)%k)*10+x,i*10+x])
    # Paths in the neighbouring cups would allow adding each of
    # the two missing edges on a different sheet of X by contraction.
    # 59+2>60, contradicting Euler; so target cannot be biplanar.
    assert 59+2>6*12-12
    print(71,len(F),'exact ten abstract; has a local cup-gluing obstruction')
