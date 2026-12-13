"""Independent exact-cover and induced-obstruction replay (Python standard library)."""
import json
from itertools import combinations
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).parent


def independent_sets(n, E, size):
    return [S for S in combinations(range(n),size)
            if all((a,b) not in E for a,b in combinations(S,2))]


def no_bare_clique(n,E,k):
    adj = [0]*n
    for u,v in E:
        adj[u] |= 1<<v
        adj[v] |= 1<<u
    @lru_cache(None)
    def visit(P,k):
        if k == 0:
            return True
        while P.bit_count() >= k:
            f=P & -P
            P^= f
            if visit(P & adj[f.bit_length()-1], k-1):
                return True
        return False
    return not visit((1<<n)-1,k)


def no_induced_alpha2(n,T,s=19):
    triples=[sum(1<<v for v in t)for t in T]
    @lru_cache(None)
    def leaf(U):
        if U.bit_count() < s:
            return False
        for t in triples:
            if t&U == t:
                return any(leaf(U^(1<<v))for v in range(n)if t>>v&1)
        return True
    return not leaf((1<<n)-1), leaf.cache_info().currsize


def cover_factory(n, triples):
    at=[[]for _ in range(n)]
    for S in triples:
        C=sum(1<<u for u in S)
        for v in S:
            at[v].append(C)
    @lru_cache(None)
    def cover(M):
        if not M:
            return True
        v=M
        smallest=None
        while v:
            h=v&-v
            v^=h
            Q=[s for s in at[h.bit_length()-1] if M&s==s]
            if not Q:
                return False
            if smallest is None or len(Q)<len(smallest):
                smallest=Q
            if len(smallest)==1:
                break
        return any(cover(M^s)for s in smallest)
    return cover


def verify(d):
    n=d['n']
    assert n==28
    E={tuple(s) for s in d['edges']}
    F={tuple(s) for s in d['host_edges']}
    assert len(E)==len(d['edges']) and all(0<=a<b<n for a,b in E)
    assert F == {s for s in E if s[1]<27}
    non=set(d['nonneighbours'])
    assert non=={u for u in range(27) if (u,27) not in E}
    w=d['host9']
    assert len(w)==27 and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in F)
    w10=d['word10']
    assert len(w10)==n and set(w10)==set(range(10))and all(w10[u]!=w10[v]for u,v in E)
    f4=independent_sets(n,E,4)
    assert f4 and set(f4)==set(map(tuple,d['alpha_four'])) and all(S[-1]==27 for S in f4)
    assert not independent_sets(n,E,5)
    triples=independent_sets(27,F,3)
    cover=cover_factory(27,triples)
    U=(1<<27)-1
    assert cover(U)
    for q in f4:
        assert not cover(U-sum(1<<v for v in q[:-1]))
    assert no_bare_clique(n,E,9)
    ok,work=no_induced_alpha2(n,independent_sets(n,E,3))
    assert ok
    print(f'28/{len(E)}: chi=10, alpha=4, {len(f4)} actual quadruples, all nonextendible; no K9 or induced 19/alpha<=2 ({work} checks)')


if __name__=='__main__':
    for d in json.loads((ROOT/'targets.json').read_text()):
        verify(d)
