#!/usr/bin/env python3
"""Replay named singleton modes and reserved-edge domains without solver libraries."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations, product
import json
from rotation_replay import verify_pages

def good(n,edges,w):
    return len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b] for a,b in edges)

def singleton_replay(record):
    d=record['chart'];n=d['n'];E=verify_pages(d)
    assert len(E)=={40:214,42:224}[n]
    K=n-34
    assert all(f in E for f in combinations(range(34,n),2))
    ranges=[range(17),range(17,34)]
    for sites in ranges:
        assert all(any(e in E for e in combinations(t,2))for t in combinations(sites,3))
    keys={(a,b) for a,b in product(range(9 if K==8 else K+1),repeat=2)}
    if K<8:keys.add((K,K+1))
    modes={tuple(map(int,k.split(','))):w for k,w in record['singleton_modes'].items()}
    assert set(modes)==keys
    for ab,w in modes.items():
        assert good(n,E,w) and w[34:]==list(range(K))
        for j,S in enumerate(ranges):
            assert all(1<=sum(w[i]==c for i in S)<=2 for c in range(9))
            assert [c for c in range(9) if sum(w[i]==c for i in S)==1]==[ab[j]]
    print('A rail',n,len(E),'named singleton modes',len(modes))

def root_replay(record):
    n=record['n'];E=verify_pages(record);U=set(range(17));roots=list(range(17,n))
    assert all(any(e in E for e in combinations(t,2)) for t in combinations(sorted(U),3))
    choices=[(a,)for a in U]+[e for e in combinations(sorted(U),2)if e not in E]
    possible=[[C for C in choices if all((a,r)not in E for a in C)]for r in roots]
    @lru_cache(None)
    def maximum_pairing(remaining):
        if len(remaining)<2:return 0
        a,*B=remaining
        out=maximum_pairing(tuple(B))
        for b in B:
            if (a,b) not in E:
                out=max(out,1+maximum_pairing(tuple(c for c in B if c!=b)))
                if out==len(remaining)//2:break
        return out
    actual=set()
    for allocation in product(*possible):
        flat=[u for C in allocation for u in C]
        if len(set(flat))!=len(flat):continue
        required=8-sum(len(C)==2 for C in allocation)
        if maximum_pairing(tuple(sorted(U-set(flat))))>=required:
            actual.add(allocation)
    x=tuple(record['reserve'])
    assert good(n,E,record['word9']) and x in E
    w=record['word9_equal_without_reserve']
    assert good(n,E-{x},w) and w[x[0]]==w[x[1]]
    assert all(e in E for e in combinations(roots,2))
    if len(roots)==2:
        amount=len(actual);expected=record['modes_unequal']
    else:
        classes={t[-1]for t in actual}
        preclasses=set()
        for a,b in product(possible[0], set(possible[1]) & set(possible[2])):
            if set(a)&set(b):continue
            needed=8-int(len(a)==2)-int(len(b)==2)
            if maximum_pairing(tuple(sorted(U-set(a)-set(b))))>=needed:
                preclasses.add(b)
        protected={C:min((B for B in classes if set(B)<=set(C)),key=lambda q:(len(q),q),default=None)
                   for C in preclasses}
        assert len(protected)==21 and all(protected.values())
        if all(protected.values()):
            print('every equal-end preclass protects a surviving closed tip class:',len(protected))
        else:
            print('only some preclasses protected:',len(protected),sum(bool(x)for x in protected.values()),
                  sorted(C for C in protected if protected[C] is None))
        # Using both ends, consider every possible equal-end preclass, not one word.
        def optimum(B):
            needs={frozenset((r,v) for r,C in zip((18,19), A[1:]) for v in C if v not in B)
                   for A in actual}
            assert frozenset() not in needs
            keys=[]
            for a in sorted(needs,key=lambda x:(len(x),sorted(x))):
                if not any(k<=a for k in keys):
                    keys.append(a)
            @lru_cache(None)
            def hit(K):
                if not K:return ()
                best=None
                p=K[0]
                for e in sorted(p):
                    h=(e,)+hit(tuple(k for k in K if e not in k))
                    if best is None or len(h)<len(best):best=h
                return best
            return hit(tuple(keys))
        two={B:optimum(B) for B in preclasses}
        root_min=min(map(len,two.values()))
        assert root_min==8
        B=next(B for B in sorted(two) if len(two[B])==root_min)
        print('minimum two-end spokes and a protected preclass',root_min,B,two[B])
        target=record['abstract_solely_added_two_end_counterpart']
        extra={tuple(e)for e in target['new_edges']};w10=target['word10']
        assert extra=={(v,r) for r,v in two[B]} and len(extra|E)==114
        assert len(w10)==20 and set(w10)==set(range(10)) and all(w10[u]!=w10[v]for u,v in E|extra)
        assert all(any((v,r) in extra for r,C in zip((18,19),A[1:])for v in C)for A in actual)
        amount=len(classes);expected=record['permitted_old_classes']
        legal=U-{v for v in U if w[v]==w[19] or (v,19)in E}
        if any(not legal.intersection(C) for C in classes):
            print('preserved equal-end pre-word blocks pure-spoke closure',
                  sorted(C for C in classes if not legal.intersection(C)))
        else:
            hit=min(k for k in range(len(legal)+1)
                    if any(all(set(a)&set(C) for C in classes)for a in combinations(sorted(legal),k)))
            print('pure-spoke closure needs at least',hit,'additional contacts even before planarity')
    assert amount==expected
    assert len(actual)==({19:165,20:3565}[n])
    print('B reserve',n,len(E),'joint assignments',len(actual),'recorded projection',amount)
    return len(actual)

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for q in d['A_named_modes']:singleton_replay(q)
    for q in d['B_reserved']: root_replay(q)
if __name__=='__main__':main()
