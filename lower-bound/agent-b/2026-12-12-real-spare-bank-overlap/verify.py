"""Check two true bank overlaps and count all spare-location modes."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json
from rotation_replay import verify_pages,edge

def clique(U):
    return set(combinations(sorted(U),2))

def normalized_modes(n,G,U,V,J):
    old=set(range(8));assert clique(old)<=G
    w=list(range(8))+[-1]*(n-8);N=[{b if a==u else a for a,b in G if u in (a,b)}for u in range(n)]
    count=Counter()
    modes=lambda:tuple(sum(w[u]==8 for u in Z)for Z in (U,V,J))
    def go(i):
        if i==n:count[modes()]+=1;return
        fail={w[u]for u in N[i]if w[u]>=0}
        for c in range(9):
            if c not in fail:w[i]=c;go(i+1)
        w[i]=-1
    go(8)
    return count

L=json.loads(Path(__file__).with_name('graphs.json').read_text())
assert len(L)==2
for r in L:
    a=r['source'];F=set.union(*verify_pages(a));G=set.union(*verify_pages(r))
    J={int(k):v for k,v in r['label_map'].items()};p=r['n']
    assert (a['n'],len(F))==(16,79)
    assert all(J[a]==J[b]for a,b in r['pairs'])
    bank=[{J[u]for u in Z}for Z in a['banks']]
    F0=clique(range(8))
    lock=a['lock_hue']
    assert lock==0 and all(J[u]==u for u in range(8))
    assert set(J)==set(range(16)) and set(J.values())==set(range(p))
    assert G=={edge(J[u],J[v])for u,v in F}
    M=[J[u]for u in a['markers']]
    assert tuple(sorted(M))==tuple(r['reserve']) and edge(*M)in G
    anchors=[set(Z)for Z in a['anchor_sets']]
    for Z,A,m in zip(bank,anchors,M):
        assert len(Z)==len(A)==4 and not Z&A and clique(Z|A)<=G
        assert all(edge(lock,u)in G for u in Z-{m})
    # Under eight colours each 8-clique uses lock's colour; its only
    # possible bank site is the marker. The two actual adjacent markers
    # cannot both use it. The supplied ordinary nine-word is checked.
    w=r['word9'];assert len(w)==p and all(0<=q<9 for q in w) and all(w[u]!=w[v]for u,v in G)
    A,B=bank;I=A&B
    C=normalized_modes(p,G,A-B,B-A,I)
    if p==14:
        assert C=={(0,1,0):12,(1,0,0):12,(1,1,0):36,(0,0,1):60}
        U=A^B;Q=I|anchors[0]
        assert len(Q)==6 and clique(Q)<=G
        assert len(U)==4 and all(edge(x,y)in G for x in Q for y in U)
        # Every missing private-to-private comparison would create a K9.
        for forfeit in clique(U)-G:
            H=G|{forfeit}
            ext=(U|{0})-Q
            assert any(clique(Q|set(Z))<=H for Z in combinations(ext,3))
    else:
        assert p==15 and C=={(0,1,0):36,(1,0,0):36,(1,1,0):216,(0,0,1):96}
    print(p,len(G),'native, exact 9, shared bank sites',len(I),'spare modes',sorted(C.items()))

for d in json.loads(Path(__file__).with_name('distinct.json').read_text()):
    n=d['n'];G=set.union(*verify_pages(d));assert n==14 and len(G)==70 and d['extra'] is None
    A,B=map(set,d['banks']);H,J=map(set,d['anchor_sets'])
    assert len(A&B)==2 and len(H&J)==3 and max(H|J)<8 and d['lock']==0
    a,b=d['marks'];assert a in A-B and b in B-A and not (H|J)&{0}
    assert G==clique(range(8))|clique(A|H)|clique(B|J)|{edge(0,u)for u in (A|B)-{a,b}}|{edge(a,b)}
    w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in G)
    C=normalized_modes(n,G,A-B,B-A,A&B)
    print(n,len(G),'exact 9 with genuinely different anchor sets and both shared sites',sorted(C.items()))
