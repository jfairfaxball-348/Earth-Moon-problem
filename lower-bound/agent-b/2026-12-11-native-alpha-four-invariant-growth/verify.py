#!/usr/bin/env python3
"""Independently check real alpha-four growth and the kept rank-eight colouring."""
import functools,json
from pathlib import Path
from rotation_replay import verify_pages

def cap(n,F):
    U=(1<<n)-1;A=[U^(1<<i)for i in range(n)]
    for u,v in F:A[u]&=~(1<<v);A[v]&=~(1<<u)
    @functools.lru_cache(None)
    def f(U):
        if not U:return 0
        v=U&-U;U^=v;i=v.bit_length()-1
        return max(f(U),1+f(U&A[i]))
    return f(U)

def main():
    q=json.loads(Path(__file__).with_name('certificate.json').read_text())
    p=q['ancestor'];z=q['expanded'];F=verify_pages(p);G=verify_pages(z)
    assert p['n']==31 and z['n']==32 and len(F)==145 and len(G)==155
    assert F<G and all(31 in e for e in G-F)
    assert cap(31,F)==cap(32,G)==4
    for d,E in [(p,F),(z,G)]:
       w=d['word8'];assert len(w)==d['n'] and all(0<=x<8 for x in w)
       assert all(w[a]!=w[b]for a,b in E)
    print('Native 31/145 to 32/155; independent cap stays four and chromatic number is eight')
    print('Actual new neighbours:',sorted(u for u,v in G-F))
if __name__=='__main__':main()
