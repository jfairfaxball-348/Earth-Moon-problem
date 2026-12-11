#!/usr/bin/env python3
"""Check both rotations, the literal weighted ring, and its chromatic certificates."""
import itertools
import json
from pathlib import Path
from rotation_replay import edge,verify_pages

def main():
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    seen=set()
    for d in data:
        n=d['n'];F=verify_pages(d);C=d['columns']
        assert len(C)==9 and all(C)
        assert sorted(u for col in C for u in col)==list(range(n))
        assert list(map(len,C))==d['weights']
        E={edge(a,b)for col in C for a,b in itertools.combinations(col,2)}
        E|={edge(a,b)for i,col in enumerate(C)for a,b in itertools.product(col,C[(i+1)%9])}
        assert F==E
        assert d['counting_lower_bound']==(n+3)//4
        w=d['word'] or d['word9'];k=d['rank'] or 9
        assert len(w)==n and all(0<=c<k for c in w)and all(w[a]!=w[b]for a,b in F)
        assert d['rank'] in (None,(n+3)//4)
        seen.add((n,len(F)))
        print(n,len(F),[len(p)for p in d['pages']],(n+3)//4,k)
    assert {(27,108),(28,117),(29,126),(30,135),(31,145)}<=seen

if __name__=='__main__':main()
