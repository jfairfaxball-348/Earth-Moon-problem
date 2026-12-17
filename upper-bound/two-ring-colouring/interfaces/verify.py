"""Exhaustive integer checks for repeated degree-twelve cliques."""
from itertools import combinations_with_replacement, product
from functools import lru_cache

UNIT = 206528
FEE = 200872
GOAL = 792176
BASE = (0, 0, 0, 31472, 49336, 67816, 75516, 84976)
EXTRA = (0, 0, 23786, 49336, 62111, 67816, 75516, 84976)
ROWS = BASE, BASE, EXTRA


@lru_cache(None)
def slots(t, m):
    return max([0] + [ROWS[t][s]+slots(t, m-s) for s in range(1, min(7, m)+1)])


def peak(s, ordinary):
    return max(2*ROWS[t][s]+slots(t, 11-s-t-(2 if t == 0 and ordinary else 0))
               for t in range(3))


def capacity():
    for t, w in enumerate(ROWS):
        assert tuple(sorted(w)) == w
        assert slots(t, 12-t) <= UNIT
        for s in (2, 3):
            assert 2*w[s] + slots(t, 11-s-t) <= UNIT
    print("s, unrestricted, two slots reserved at t=0, total bound, capacity")
    for s in range(4, 8):
        x, y = peak(s, False), peak(s, True)
        print(s, x, y, 2*x+(s-2)*y, s*UNIT)
        assert 2*x+(s-2)*y <= s*UNIT


def lengths(r):
    if 'X' in r:
        j = r.index('X')
        r = r[j:]+r[:j]
    return [len(piece) for piece in r.split('X') if piece]


def receipts():
    assert 4*FEE >= GOAL
    assert 6*FEE <= UNIT+(UNIT+GOAL) and 7*FEE <= UNIT+2*(UNIT+GOAL)
    for h in (0, 1):
        assert (7-h)*BASE[7-h]+(2+h)*FEE >= GOAL
    for h in range(4):
        costs = []
        for a in (0, 3, 4, 5):
            for word in map(''.join, product("XM", repeat=11)):
                if word.count('X') != h:
                    continue
                parts = [(min(2, r.count('X')), n) for r in (word[:a], word[a:])
                         for n in lengths(r)]
                if all(n <= 7 for t, n in parts):
                    costs.append(h*FEE+sum(n*ROWS[t][n] for t, n in parts))
        print("exceptional neighbours", h, "minimum", min(costs))
        assert min(costs) >= GOAL
    for g in (1, 2, 3):
        c = min(h*FEE+sum(n*BASE[n] for n in p) for h in range(4)
                for p in combinations_with_replacement(range(8), 1+g+h) if sum(p) == 11-h)
        print("gaps", g, "minimum", c, "cost", (GOAL-c+g-1)//g)
        assert c >= GOAL - 296016*g
    assert 3*296016 >= GOAL
    assert max(peak(s, False)-peak(s, True) for s in range(4, 8)) == 18480
    assert 2*(UNIT+GOAL)-2*(FEE+296016)-4*18480 == 929712
    assert (UNIT+GOAL)*24 == 23968896 > UNIT*116
    assert UNIT+GOAL-FEE == 797832


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    capacity()
    receipts()
