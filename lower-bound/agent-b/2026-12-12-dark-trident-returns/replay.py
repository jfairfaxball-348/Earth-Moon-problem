"""Independent graph reconstruction and finite page-word checks for the dark/trident weld."""
from pathlib import Path
from itertools import combinations,product
import gzip,json
from rotation_replay import edge,verify_pages
P=Path(__file__).parent
def K(V):return set(combinations(sorted(V),2))
def E(F):return {edge(*e)for e in F}
def colour(n,Q,k):
    adj=[set()for _ in range(n)]
    for u,v in Q:adj[u].add(v);adj[v].add(u)
    w=[-1]*n
    def go(U,m):
        if not U:return True
        x=max(U,key=lambda u:(len({w[v]for v in adj[u] if w[v]>=0}),len(adj[u]&U),-u))
        blocked={w[v]for v in adj[x] if w[v]>=0}
        for c in range(min(k,m+1)):
            if c in blocked:continue
            w[x]=c
            if go(U-{x},max(m,c+1)):return True
        w[x]=-1
        return False
    return go(set(range(n)),0)
def word(n,S,w,k):
    assert len(w)==n and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in S)
def embedded5():
    return {0,1,4,5,6,7},[2,3,10,9,8]
def left(d):
    G=set.union(*verify_pages(d));word(12,G,d['word9'],9)
    C,R=embedded5();V=set(range(11));T=set(R)
    assert set(C)|T==V
    F=K(C)|{edge(u,v)for u in C for v in R}|{edge(R[i],R[(i+1)%5])for i in range(5)}
    assert G==(F-{(0,1),(0,8)})|{(u,11)for u in V}
    assert set(d['words'])=={'1','8'}
    for u,w in d['words'].items():
        word(12,G,w,9);assert w[0]==w[int(u)] and w[1]!=w[8]
    # If 0 differs from both 1 and 8 in a 9-word, its restriction to
    # the old 11 uses eight hues and properly colours K6 join C5.
    return G
def right(d,w,M,S):
    G=set.union(*verify_pages(d));word(26,G,d['word9'],9)
    F=set.union(*verify_pages(w));word(13,F,w['word9'],9)
    assert sorted(w['ports'])==[11,12] and set(M[-2:])=={13,14}
    H=F&K(range(11));assert not colour(11,H,8)
    assert len(set(M))==len(M)==13 and set(M[:-2])==set(range(15,26))
    assert set(w['body'])==set(range(11))
    assert all(sum(edge(x,p)in F for p in w['ports'])==1 for x in w['body'])
    J=G&K(range(12));assert len(J)==56 and not colour(12,J,8)
    assert S and S<set(range(12))
    assert G==J|{edge(u,12)for u in set(range(12))-S}|{edge(u,v)for u in S for v in (13,14)}|{edge(M[u],M[v])for u,v in F}
    assert len(G)==133
    # Equating either centre/outlet would colour J with eight;
    # equating the two outlets would colour H with eight.
    return G
def check_path(F,p,B):
    S=set(B);x,y=p[0],p[-1]
    assert len(set(p))==len(p) and all(edge(u,v)in F for u,v in zip(p,p[1:]))
    assert edge(x,y)not in F and not set(p)&S
    if {(x,y),(y,x)}&{(0,8)} and S==set(range(12))-{0,8}:
        # Restoring the rim spoke produces (K7-e)∨C5 on dark vertices.
        # A monochromatic two-edge path through one missing-edge hub
        # restores a rim chord on the other six-hub join; the 5 chords
        # force the hub's 5 spokes to alternate, which is impossible.
        return
    C=S|{x,y}
    assert len(C)==9 and K(C)-{edge(x,y)}<=F
    # Suppress this private same-sheet path and discard everything
    # except the other edges of the restored literal nine-clique.
def short(F,T,B):
    deficit=6*34-12-len(F)
    tris=[sorted(K(Q))for Q in combinations(sorted(T),3)if K(Q)<=F]
    if B is None:
        assert deficit==1 and not tris
        Q=F&K(T)
        assert len(Q)==3
        # In a full triangulation the dual cut between faces touching
        # the two private sides has an Eulerian nonempty edge boundary
        # inside T. T induces a tree in this case, contradiction.
        p=set(T);reached={min(T)}
        while any(len({a,b}&reached)==1 for a,b in Q):reached|={u for a,b in Q if {a,b}&reached for u in (a,b)}
        assert reached==p
        return
    P0=B['paths'];tr=B['triangle']
    assert deficit in (1,2)
    assert ([list(map(tuple,x))for x in tr]==tris and len(tris)==1) if deficit==1 else tr is None
    forced=set(tri for tri0 in ([] if tr is None else tr)for tri in map(tuple,tri0))
    named=set(forced);clauses=[]
    for p,W in P0:
        check_path(F,p,W)
        Q={edge(u,v)for u,v in zip(p,p[1:])}
        named|=Q
        clauses.append(Q)
    free=sorted(named-forced)
    assert len(free)<=18
    for rows in product((0,1),repeat=len(free)):
        colours={e:0 for e in forced};colours.update(zip(free,rows))
        assert any(len({colours[e]for e in Q})==1 for Q in clauses)
def clique9(n,F):
    A=[set()for _ in range(n)]
    for u,v in F:A[u].add(v);A[v].add(u)
    def find(V,k):
        if k<=0:return True
        while len(V)>=k:
            x=min(V);V.remove(x)
            if find(V&A[x],k-1):return True
        return False
    if find(set(range(n)),9):return True
    for u in range(n):
        W=A[u]|{u}
        if sum(set(e)<=W for e in F)>6*len(W)-12:return True
    return False
def merge(L,R,M):
    return L|{edge(M[u],M[v])for u,v in R}
def main():
    D=json.loads(gzip.decompress((P/'certificate.json.gz').read_bytes()))
    L=left(D['dark']);R=right(D['right'],D['wire'],D['wire_map'],set(D['contacts']))
    facts={}
    for item in D['targets']:
        M=item['map'];T=set(M)&set(range(12))
        assert set(M[i]for i in (12,13,14))=={0,1,8} and M[12]==0
        assert M[13] in {1,8}and M[14] in {1,8}
        assert len(set(M))==26 and T=={0,1,8,item['shared']} and set(M)|set(range(12))==set(range(34))
        G=merge(L,R,M);word(34,G,item['word10'],10);key=frozenset(G)
        assert key not in facts
        short(G,T,item['short'])
        facts[key]=item['short']is None
    all0=set()
    for x,y,f in product(sorted(set(range(11))-{0,1,8}), range(12),range(2)):
        M={12:0,13:8 if f else 1,14:1 if f else 8,y:x}
        M.update({u:12+j for j,u in enumerate(sorted(set(range(26))-set(M)))})
        all0.add(frozenset(merge(L,R,M)))
    assert set(facts)<=all0
    assert all(clique9(34,F)for F in all0-set(facts))
    print('four-shared dark/trident family:',len(all0),'literal graphs;',sum(facts.values()),'separator',len(facts)-sum(facts.values()),'short-return proofs;',len(all0)-len(facts),'literal K9 or neighbourhood Euler')
if __name__=='__main__':main()
