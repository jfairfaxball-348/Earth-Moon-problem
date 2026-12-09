"""Exact K4,4 conflict exclusion: 41 joins and four exceptional ear patches.
Run from the Agent 4 directory: python check_conflict_k44.py
"""
from itertools import combinations, combinations_with_replacement, permutations, product
from check_conflict_bicliques import coefficient

E4 = tuple(combinations(range(4), 2))
INDEX = {e:i for i,e in enumerate(E4)}
TABLE = '''
0 0 22222222 90
0 1 22223222 42
0 3 22224330 -6
0 11 22224322 12
0 12 22223322 22
0 13 22224430 6
0 15 22225421 -3
0 30 22224440 -6
0 63 22225432 3
1 1 32223222 18
1 3 32224330 -3
1 11 32224322 4
1 12 32223322 10
1 13 32224430 3
1 15 32225421 -1
1 30 32224440 -3
1 63 32225432 1
3 3 43324220 -1
3 11 43324320 -1
3 12 43323320 -4
3 13 43324320 -4
3 15 43325320 -1
3 30 43324411 -3
3 63 43325430 -1
11 12 43223322 3
11 13 43224430 1
11 15 43225412 -2
11 30 43224440 -1
12 12 33223322 6
12 13 33224430 1
12 15 33225412 -2
12 30 33224440 -1
12 63 33225432 1
13 13 44324320 3
13 15 44325320 1
13 30 44324420 1
13 63 44325430 1
15 15 54333411 -1
15 30 54334410 1
30 30 44444400 6
30 63 44445410 2
'''
# exceptional join: K3 + K1 on each shore, with one ear to the first K3
# and optionally a single other edge. The last five sites have three orbits.
EARS = ((-1, '543243121', 2), (3, '543343121', 2),
        (4, '543254111', -2), (7, '543243131', 2))


def canonical(mask):
    return min(sum(1 << INDEX[tuple(sorted((p[u],p[v])))]
                   for j,(u,v) in enumerate(E4) if mask >> j & 1)
               for p in permutations(range(4)))


def allowed_masks():
    # Every shore is the disjoint union of its clique groups, plus a matching
    # of edges between groups. Enumerate labelled group assignments exactly.
    result = set()
    for group in product(range(4),repeat=4):
        for mask in range(64):
            d = [0]*4
            for i,(u,v) in enumerate(E4):
                edge = (mask >> i) & 1
                if group[u] == group[v] and not edge:
                    break
                if group[u] != group[v] and edge:
                    d[u] += 1
                    d[v] += 1
            else:
                if max(d) <= 1:
                    result.add(canonical(mask))
    return result


def omega(mask):
    return max(len(S) for r in range(1,5) for S in combinations(range(4),r)
               if all(mask >> INDEX[e] & 1 for e in combinations(S,2)))


def join(a,b):
    return sorted([(u,v) for j,(u,v) in enumerate(E4) if a >> j & 1]
                  + [(u+4,v+4) for j,(u,v) in enumerate(E4) if b >> j & 1]
                  + [(u,v) for u in range(4) for v in range(4,8)])


def main():
    masks = allowed_masks()
    assert masks == {0,1,3,11,12,13,15,30,63}
    possible = {(a,b) for a,b in combinations_with_replacement(sorted(masks),2)
                if omega(a)+omega(b) <= 6}
    assert len(possible) == 42 and (11,11) in possible
    observed = set()
    for row in TABLE.strip().splitlines():
        a,b,t,c = row.split()
        a,b,c = int(a),int(b),int(c)
        assert (a,b) not in observed and c != 0 and len(t) == 8
        assert coefficient(join(a,b),tuple(map(int,t))) == c, row
        observed.add((a,b))
    assert observed == possible - {(11,11)} and len(observed) == 41
    for v,t,c in EARS:
        edges = join(11,11) + [(u,8) for u in (0,1,2)]
        if v >= 0:
            edges.append((v,8))
        assert len(t) == 9 and c != 0
        assert coefficient(sorted(edges),tuple(map(int,t))) == c,(v,t,c)
    print('PASS: 41 signed join coefficients; all four exceptional ear coefficients.')

if __name__ == '__main__':
    main()
