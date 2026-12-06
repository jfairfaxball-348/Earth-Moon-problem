"""Finite cross-check of the two-prescribed-colours path argument."""
from itertools import combinations,product


def extends(lists, q):
    n=len(lists)
    a=set(lists[0])-{q}
    for j in range(1,n):
        b=set(lists[j]) if j<n-1 else set(lists[j])-{q}
        a={w for w in b if any(v!=w for v in a)}
    return bool(a)


def main():
    types=list(combinations(range(4),2))
    ntests=0
    for n in range(2,7):
        for lists in product(types,repeat=n):
            ntests+=1
            if not extends(lists,0) and not extends(lists,1):
                assert all(L==(0,1) for L in lists)
    print('Verified',ntests,'two-list paths, for both prescribed colours.')


if __name__=='__main__':
    main()
