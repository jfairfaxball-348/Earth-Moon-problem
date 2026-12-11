#!/usr/bin/env python3
"""Verify native Sulanke extensions and their exact exposed singleton pairs."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import json
from rotation_replay import verify_pages

def check(d):
    n=d['n'];E=verify_pages(d)
    old=set(d['old_rank9_vertices']);rim=set(d['pentagon']);K=old-rim
    assert len(old)==11 and len(rim)==5 and len(K)==6
    assert set(combinations(sorted(K),2))<E
    assert all(tuple(sorted((x,y)))in E for x in K for y in rim)
    for x in rim:assert sum(tuple(sorted((x,y)))in E for y in rim-{x})==2
    assert len(E)==d['m'] and all(any(e in E for e in combinations(a,2)) for a in combinations(range(n),3))
    w=d['word9']
    assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
    @lru_cache(None)
    def perfect(S):
        if not S:return True
        a,*T=S
        return any((a,b) not in E and perfect(tuple(x for x in T if x!=b))for b in T)
    count=18-n
    out=[S for S in combinations(range(n),count)if perfect(tuple(v for v in range(n)if v not in S))]
    assert out and all(set(S)<=old for S in out)
    return out

def main():
    K=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d in K:
        out=check(d)
        assert [list(s)for s in out]==d['singleton_site_sets']
        print('actual graph',d['n'],d['m'],'possible singleton-site sets',len(out),
              'markers appearing in them',sorted({u for S in out for u in S}))
if __name__=='__main__':main()
