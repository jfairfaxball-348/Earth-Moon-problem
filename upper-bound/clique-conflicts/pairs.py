from itertools import combinations, combinations_with_replacement, product
from functools import cache


def rows(n, widths):
    # Construct column masks in nonincreasing order by refining classes.
    def rec(left, place, cells, prev):
        if not left:
            yield tuple(prev)
            return
        for amounts in product(*(range(len(cell)+1) for cell in cells)):
            if sum(amounts) != left[0]:
                continue
            split = [part for c,m in zip(cells,amounts)
                     for part in (c[:m],c[m:]) if part]
            added = {v for c,m in zip(cells,amounts) for v in c[:m]}
            yield from rec(left[1:], place+1, split, prev+[added])
    yield from rec(widths, 0, [list(range(n))], [])


def bad(n, edge, sizes):
    w=n-3
    allpairs = set(combinations(range(n),2))
    @cache
    def cover(f, sizes):
        if not f:
            return ()
        if not sizes or len(f) > sum(t*(t+1)//2 for t in sizes):
            return None
        for group in combinations(range(n),sizes[0]+1):
            sub=cover(f.difference(combinations(group,2)),sizes[1:])
            if sub is not None:
                return (group,)+sub
    for a,b,c in rows(n,[w+edge,w+edge,w]):
        if not edge and a&b&c:
            continue
        pairs=frozenset(tuple(sorted((i,j))) for i in a for j in b
                        if i != j and (i in c or j in c or
                                       (not edge and bool({i,j} & (a&b&c)))))
        if not edge:
            pairs |= frozenset(tuple(sorted((i,j))) for i in a&b for j in c if i!=j)
        possible = cover(pairs, sizes)
        if possible is not None:
            yield (a,b,c), pairs, possible

if __name__=='__main__':
    for n in (6,7):
        for edge in (0,1):
            for sizes in ([(4,), (3,1), (2,2),(2,1,1),(1,)*4] if n == 6 else
                          [(5,), (4,1), (3,2), (3,1,1), (2,2,1), (2,1,1,1), (1,)*5]):
                data = list(bad(n,edge,sizes))
                print(n,edge,sizes,len(data),data[:1])
