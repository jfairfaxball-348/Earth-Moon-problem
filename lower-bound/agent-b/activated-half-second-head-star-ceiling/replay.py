"""Replay exact colour words and labelled protected-arm obstructions."""
from pathlib import Path
from itertools import combinations,product
import json
def e(a,b):return tuple(sorted((a,b)))
def clique(A,E):
    assert len(set(A))==len(A)
    assert all(e(a,b) in E for a,b in combinations(A,2))
def linked(E,k):
    _,C,a,R=k
    assert len(C)==8 and a not in C
    clique(C,E)
    assert {u for u in C if e(a,u) not in E}=={v for v,_ in R}
    for b,D in R:
        assert len(D)==8 and not(set(D)&(set(C)|{a}));clique(D,E)
        assert all(e(a,u) in E or e(b,u) in E for u in D)
        assert any(e(a,u) in E for u in D)
        assert any(e(b,u) in E for u in D)
    # If a,b were disconnected on both sheets of D+a+b, identifying
    # them in the two sheets independently gives a literal K9. Thus
    # their exterior path exists on some sheet for each missing b.
    # Contract the corresponding a-components outside C separately.
def main():
    T=json.loads(Path(__file__).with_name('graph.json').read_text())
    for d in T['halves']:
        E=set(map(tuple,d['edges']));n=d['n']
        assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
        q,h=d['heads'];Z=set(d['donor']);B=set(d['bank']);L=d['actual_live']
        S=set(d['private_selector']);assert S==set(range(n))-Z-B-{h,q} and len(S)==11
        assert len({x for x in E if set(x)<=S|{q}})==59
        assert all(e(h,b) not in E and b in B|Z for b in L)
        linked(E|{e(h,u)for u in L},d['all_live_linking'])
        W={int(k):v for k,v in d['bank_words'].items()};assert set(W)==set(L)
        for b,V in W.items():
            assert set(map(int,V))<=S and len(V)>=8
            for v,w in V.items():
                assert len(w)==n and set(w)==set(range(9)) and all(w[x]!=w[y]for x,y in E)
                assert {u for u in range(n)if w[u]==w[h]}=={h,b,int(v)}
        if 'small_link' in d:linked(E|{e(h,8)},d['small_link'])
        print(n,len(E),h,L,[len(W[t])for t in L])
    d=T['binary'];E=set(map(tuple,d['edges']));k=d['protected_clique']
    assert len(k)==9 and e(d['root'],d['protected'])not in E
    clique(k,E|{e(d['root'],d['protected'])})
    print(d['n'],len(E),d['root'],d['protected'],'literal K9 after return')
if __name__=='__main__':
    main()
