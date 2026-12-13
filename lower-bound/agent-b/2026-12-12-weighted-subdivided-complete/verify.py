"""Arithmetic and literal graph replay for the weighted subdivided-complete quotient theorem."""
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
import json
def e(a,b):return tuple(sorted((a,b)))
def K(S):return set(combinations(sorted(S),2))
def join(A,B):return {e(u,v)for u,v in product(A,B)}
def graph(H,M,P):
    E=K(H)|K({u for A in M for u in A})
    for A,B in zip(M,P):
        E|=K(B)|join(B,H)|join(B,A)
    return E
def block(h,arms):
    blocks=[];s=h
    for m,p in arms:
        blocks.append((list(range(s,s+m)),list(range(s+m,s+m+p))));s+=m+p
    M,P=map(list,zip(*blocks));H=list(range(h))
    return s,graph(H,M,P),H,M,P
def linked(h,arms):
    return any(i!=j and p+h==8 and q+b==8
               for i,(a,p) in enumerate(arms)for j,(b,q) in enumerate(arms))
def cases():
    seen=set();count=0
    for r in range(1,9):
        for h in range(1,8):
            opts=[(m,p)for m in range(1,8)for p in range(1,8)if m+p<=8 and h+p<=8]
            if r<2 or h<2 or 7-r-h<0:continue # necessary inequalities proved in the note
            for arms in combinations_with_replacement(opts,r):
                M=sum(m for m,p in arms)
                if M+(r==2)>8:continue
                if sum(m+p for m,p in arms)+(r-1)*h<9*r+1:continue
                count+=1
                if not linked(h,arms):
                    seen.add((h,arms))
    assert seen=={(4,((2,4),(3,4),(3,4))),(3,((2,5),(2,5),(2,5),(2,5)))}
    assert all(sum(m for m,p in a)==8 for h,a in seen)
    return count,sorted(seen)
def word(E,w,k):
    return len(set(w))==k and all(0<=x<k for x in w) and all(w[u]!=w[v]for u,v in E)
def obstructed_k(h,arms,k):
    M=sum(m for m,p in arms)
    hit=sum(max(0,h+m+p-k)for m,p in arms)
    return max([h,M]+[max(h+p,m+p)for m,p in arms])>k or hit>h
def replay():
    c,seen=cases();print(c,'bad nine-colour arithmetic profiles; two survive the linking filter')
    J=json.loads(Path(__file__).with_name('evidence.json').read_text())
    for h,A in seen:
        n,E,H,M,P=block(h,A)
        if h==4:
            assert (n,len(E))==(24,132)
            i=next(i for i in range(len(M))if len(M[i])==2)
            S=H+M[i];assert {f for f in E if set(f)<=set(S)}==K(H)|K(M[i])
            assert not any((E&join(P[i],set(range(n))-set(P[i])-set(S))))
            # Two edge-disjoint cycles in K4 would each be triangles since K4 has six edges.
            assert all(K(X)&K(Y)for X,Y in combinations(combinations(H,3),2))
        else:
            assert (n,len(E))==(31,171) and all(len(x)==2 for x in M)
            for i in range(4):
                S=H+M[i];assert {f for f in E if set(f)<=set(S)}==K(H)|K(M[i])
                assert not (E&join(P[i],set(range(n))-set(P[i])-set(S)))
    E=graph([24,25],[range(0,2),range(2,4),range(4,6)],[range(6,12),range(12,18),range(18,24)])
    assert E==set(map(tuple,J['agent_b_floor_ceiling_edges'])) and len(E)==133
    for d in J['agent_a']:
        A=d['sizes'];blocks=[];s=0
        for p in A:blocks.append(list(range(s,s+p)));s+=p
        H=blocks[6];M=[blocks[i]for i in (1,2,3)];P=[blocks[i]for i in (5,4,0)];E=graph(H,M,P)
        assert len(E)==d['m'] and len(d['word10'])==s and word(E,d['word10'],10)
        assert linked(2,tuple((len(A),len(B))for A,B in zip(M,P)))
        assert obstructed_k(2,tuple((len(A),len(B))for A,B in zip(M,P)),9)
    print('A exact-ten 26/133 and 26/135 checked and excluded by a literal linking subgraph')
    for d in J['mixed_hypergraph_originals']:
        S=d['hyperedges'];E=set(map(tuple,d['edges']))
        assert d['n']==len(S)==28 and E=={(a,b)for a,b in combinations(range(28),2)if S[a]&S[b]}
        assert all(any(a&b for a,b in combinations(C,2))for C in combinations(set(S),4))
        assert any(not (a&b or a&c or b&c)for a,b,c in combinations(set(S),3))
        assert word(E,d['word10'],10)
    print('A three exact-ten mixed-intersection graphs really have alpha=3 and order 28')
    # Literal incidence and edge budget of the two completed nonliteral private replacements.
    n,E,H,M,P=block(2,((2,8),(2,8),(2,6)))
    for S in P[:2]:
        # K3 joined C5 instead of K8 on the same body labels.
        E-=(K(S[3:])-{e(u,v)for u,v in zip(S[3:],S[4:]+S[3:4])})
    assert (n,len(E))==(30,165)
    for i in range(3):
        S=H+M[i]
        assert {f for f in E if set(f)<=set(S)}==K(H)|K(M[i])
        assert not (E&join(P[i],set(range(n))-set(P[i])-set(S)))
    if 'sharp' in J:
        from rotations import check
        for d in J['sharp']:
            n,E,*_=block(d['h'],d['arms'])
            assert d['n']==n and set(map(tuple,d['edges']))==E
            assert obstructed_k(d['h'],d['arms'],8) and not obstructed_k(d['h'],d['arms'],9)
            assert word(E,d['word9'],9)
            Q=[set(map(tuple,S))for S in d['pages']]
            assert len(Q)==2 and not (Q[0]&Q[1]) and Q[0]|Q[1]==E
            for q,R in zip(Q,d['rot']):check(n,q,R)
            print('sharp biplanar nine-colour control',n,len(E),*(len(q)for q in Q))
if __name__=='__main__':replay()
