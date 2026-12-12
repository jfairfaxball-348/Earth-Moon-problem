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

