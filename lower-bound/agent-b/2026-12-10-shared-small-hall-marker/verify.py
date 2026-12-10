"""Replay literal embeddings and ordinary nine-colour projections, with no dependencies."""
from itertools import combinations, permutations, product
import json
from pathlib import Path
from rotation_replay import edge, verify_pages

def marker_words(E, s):
    clique=tuple(range(6))
    rim=set(range(6,11))
    assert all(edge(a,b) in E for a,b in combinations(range(6),2))
    assert all(edge(a,b) in E for a in clique for b in rim)
    assert all(sum(edge(a,b) in E for b in rim-{a})==2 for a in rim)
    assert all(edge(a,b) in E for a,b in combinations(range(11,s),2))
    for root in sorted(rim):
        p,*rest=sorted(rim-{root})
        for q in rest:
            a,b=sorted(set(rest)-{q})
            if edge(p,q) in E or edge(a,b) in E:
                continue
            C={**dict(enumerate(clique)),p:6,q:6,a:7,b:7,root:8}
            if any(C[u]==C[v] for u,v in E if v<11):
                continue
            for extra in permutations(range(9),s-11):
                w=tuple(C[u] for u in range(11))+extra
                if all(w[u]!=w[v] for u,v in E if v<s):
                    yield w

def measure(d,s):
    E=verify_pages(d)
    n=d['n']; rows=set(marker_words(E,s)); blocked=set(); example=None
    out=range(s,n)
    for w in rows:
        choices=[set(range(9))-{w[v] for v in range(s) if edge(u,v) in E} for u in out]
        z=next((w+T for T in product(*choices) if all(T[u-s]!=T[v-s] for u,v in E if u>=s)),None)
        if z is None:
            blocked.add(w)
        else:
            assert all(z[u]!=z[v] for u,v in E)
            example=z
    assert example is not None
    return E,rows,blocked

def covering_star_leaves(E, Y):
    # Distinct veto masks suffice: a repeated one could be deleted from a cover.
    K={p for p in E if p[-1]<13}
    order=sorted(Y); full=(1<<len(order))-1
    groups={}
    for N in combinations(range(13),9):
        mask=sum(1<<i for i,w in enumerate(order) if len({w[u] for u in N})==9)
        if mask:
            groups.setdefault(mask,[]).append(sum(1<<u for u in N))
    assert not any(t==full for t in groups)
    tight=[]
    masks=[(1<<u)|(1<<v) for u,v in K]
    for P in range(1<<13):
        if P.bit_count()<5:
            continue
        s=6*P.bit_count()-12-sum(A&P==A for A in masks)
        if s<9:
            tight.append((P,s))
    counts=[]
    for k in (2,3):
        hits=0
        for group in combinations(groups,k):
            union=0
            for mask in group:
                union|=mask
            if union!=full:
                continue
            for T in product(*(groups[mask] for mask in group)):
                assert any(sum(max(0,(S&N).bit_count()-6) for N in T)>slack for S,slack in tight)
                hits+=1
        counts.append(hits)
    assert counts==[5,1635]
    print('Five covering pairs and 1635 distinct-veto covering triples violate a hereditary Euler bound.')

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    E,X,B=measure(D['projected'],13)
    assert (len(E),len(X),len(B))==(66,174,6)
    assert sum(13 in p for p in E)==9
    print('14/66: 6 of 174 projections vetoed by one actual nine-neighbour vertex; proper nine remains')
    F,P,C=measure(D['parent'],15)
    G,Q,A=measure(D['changed'],15)
    Z=P&Q; n0=len((A-C)&Z); n1=len((C-A)&Z)
    assert (len(F),len(P),len(C))==(95,2760,306)
    imap={u:v for u,v in enumerate(D['projected']['source_labels'])}
    assert {edge(imap[u],imap[v]) for u,v in E}=={p for p in F if set(p)<=set(imap.values())}
    assert (len(G),len(Q),len(A))==(95,2100,282)
    H=F.copy()
    for a,b in D['changed']['moves']:
        assert tuple(a) in H and tuple(b) not in H
        H.remove(tuple(a)); H.add(tuple(b))
    assert H==G
    assert (len(Z),n0,n1)==(1308,0,0)
    print('18/95: marker modes and extendible modes',len(P),len(P-C),'->',len(Q),len(Q-A))
    print('Common marker modes',len(Z),'new and lost receiver vetoes on these modes',n0,n1)
    if 'pair' in D:
        d=D['pair'];T,Y,J=measure(d,13)
        assert (len(T),len(Y),len(J))==(75,174,21)
        assert {p for p in T if p[-1]<14}==E
        assert (13,14) not in T and [len(q) for q in d['pages']]==[38,37]
        each=[{w for w in Y if len({w[u] for u,x in T if x==v})==9} for v in (13,14)]
        assert list(map(len,each))==[6,16] and each[0]|each[1]==J
        print('15/75: genuinely shared marker, blocked',len(J),'of',len(Y))
        covering_star_leaves(T,Y)
if __name__=='__main__':main()
