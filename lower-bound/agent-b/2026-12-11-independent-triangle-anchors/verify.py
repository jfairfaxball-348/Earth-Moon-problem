"""Verify an independent old-body rainbow and the stripped-anchor growth charts."""
import json,itertools as I
from pathlib import Path
from rotation_replay import edge as E,verify_pages
def col(F,w,n):
    assert len(w)==n and len(set(w))<=9 and all(w[a]!=w[b]for a,b in F)
def old(F):
    W=set(range(11));C={v for v in W if all(E(v,z)in F for z in W-{v})};B=W-C
    assert len(C)==6 and len(B)==5 and all(sum(E(v,z)in F for z in B-{v})==2 for v in B)
    return W
def covers(F,V,p,q):
    assert E(p,q)not in F and all(E(v,p)in F or E(v,q)in F for v in V)
def frame(F,d):
    V=old(F);S=set(d['frame'])
    assert len(S)==8
    (p,q),=set(I.combinations(sorted(S),2))-F
    assert p in {11,12,13} and q in {11,12,13}
    covers(F,V,p,q)
def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text());t=D['triangle'];F=verify_pages(t)
    assert t['n']==14 and list(map(len,t['pages']))==[36,36]
    V=old(F);J=t['ports'];assert J==[11,12,13]
    for p,q in I.combinations(J,2):covers(F,V,p,q)
    assert {v for v in V if E(v,11)not in F}=={5,9} and E(5,9)in F
    assert all(E(v,z)in F for v,z in I.product((5,9),(12,13)))
    for a,w in t['named_words'].items():
        col(F,w,14);assert w[int(a)]==w[11]
    print('14/72 independent three-hue module; first port has exact two real named choices')
    h=D['compact'];F=verify_pages(h);frame(F,h);col(F,h['word9'],17)
    assert h['n']==17 and list(map(len,h['pages']))==[43,42]
    print('17/85 two-anchor eight-hue frame')
    y=D['reader'];F=verify_pages(y);frame(F,y);S=set(y['frame']);u=y['reader'];a,=S-set(y['contacts'])
    assert (y['n'],len(F))==(19,101) and {v for v in S if E(v,u)in F}==S-{a}
    for k,w in y['mode_words'].items():
        col(F,w,19);assert (w[u]==w[a])==bool(int(k))
    print('19/101 real binary reader: omitted hue or true ninth hue')
    for d in D['adjacent']:
        F=verify_pages(d);h=d['source'];frame(F,h);H=set(h['frame']);a,b=d['readers']
        assert d['n']==19 and (a,b)==(17,18) and E(a,b)in F
        assert a not in H and b not in H
        # No other old contacts: the two complete lists are exact.
        defs=[{-1}|{v for v in H if E(v,u)not in F}for u in (a,b)]
        assert all({v for v in range(17)if E(u,v)in F}==H-(allowed-{-1})for u,allowed in zip((a,b),defs))
        expected={(i,j)for i,j in I.product(*defs)if i!=j}
        assert {tuple(map(int,k.split(',')))for k in d['mode_words']}==expected
        for k,w in d['mode_words'].items():
            col(F,w,19);i,j=map(int,k.split(','));spare,=set(range(9))-{w[v]for v in H}
            assert w[a]==(w[i]if i>=0 else spare) and w[b]==(w[j]if j>=0 else spare)
        print('native adjacent observers',len(F),list(map(len,d['pages'])),len(expected),'exact output patterns')
if __name__=='__main__':main()
