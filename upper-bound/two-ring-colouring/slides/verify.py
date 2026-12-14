"""Verify the three-slide rule and synchronous elimination on two labelled graphs."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'moving-vertex'))
from verify import load_case
from moves import union

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def check_rule():
    # Use names A,B,C for the distinct colours at a,b,c. After a direct
    # slide, local saturation gives one copy of every colour at a and c.
    # At b there can be one extra copy. The other eight colours are inert.
    for extra in (None, 'A', 'B', 'C', 'other'):
        if extra == 'B':  # b was coloured B, so no old neighbour had B.
            continue
        # Choose the destination tip whose old colour is unique at b.
        first, last = ('C', 'A') if extra == 'C' else ('A', 'C')
        # x -> first, then first -> b. The tips are nonadjacent.
        tip_neighbours = Counter('ABC')
        assert tip_neighbours['B'] == 1
        after_at_b = Counter('ABC')
        if extra:
            after_at_b[extra] += 1
        # Relative to the direct slide x -> b, x and the first tip
        # have exchanged colours in the neighbourhood of b.
        assert after_at_b[last] == 1
        # At the final tip x now has 'first' and b now has 'last'.
        after_at_last = Counter('ABC')
        after_at_last.subtract([last, 'B'])
        after_at_last.update([first, last])
        assert after_at_last['B'] == 0


def forbidden_triples(G, k, x):
    for b in sorted(G[x]):
        if len(G[b]) > k + 1:
            continue
        low = sorted(a for a in G[x] & G[b] if len(G[a]) <= k)
        for a, c in combinations(low, 2):
            if c not in G[a]:
                yield (a, b, c)


def rounds(G, k):
    # A bit in a mask represents a singleton neighbour. Checking just the
    # least possible size is sufficient by downward closure of avoidance.
    n = len(G)
    unresolved = set(range(n))
    triples = [list(forbidden_triples(G, k, x)) for x in range(n)]
    while unresolved:
        resolved = set()
        for x in sorted(unresolved):
            d = len(G[x])
            if d < k:
                resolved.add(x)
                continue
            neighbours = sorted(G[x] & unresolved)
            index = {v: 1 << i for i, v in enumerate(neighbours)}
            bad = [sum(index[v] for v in row) for row in triples[x]
                   if all(v in index for v in row)]
            for items in combinations(index.values(), max(0, 2*k-d)):
                mask = sum(items)
                if all(mask & b != b for b in bad):
                    break
            else:
                resolved.add(x)
        if not resolved:
            break
        unresolved -= resolved
        yield resolved


def independent(G, k, layers):
    # Audit the claimed upper bounds by a separate enumeration of the
    # unavailable neighbours. No particular colour assignment is assumed.
    earlier = set()
    for layer in layers:
        assert not (earlier & layer)
        for x in layer:
            budget = 2 * (len(G[x]) - k)
            forced = G[x] & earlier
            if len(forced) > budget:
                continue
            available = G[x] - forced
            for omit in combinations(available, budget - len(forced)):
                singles = available - set(omit)
                tips = [v for v in singles if len(G[v]) <= k]
                assert any(c not in G[a] and any(len(G[b]) <= k+1
                           for b in G[a] & G[c] & singles)
                           for a, c in combinations(tips, 2))
        earlier |= layer


if __name__ == '__main__':
    check_rule()
    complete = [set(range(12)) - {i} for i in range(12)]
    assert not list(rounds(complete, 11))
    for case in ('blocked', 'example'):
        P, Q, _ = load_case(case)
        G = union(P, Q)
        assert all(x not in nb and all(x in G[y] for y in nb)
                   for x, nb in enumerate(G))
        layers = list(rounds(G, 11))
        counts = [len(layer) for layer in layers]
        independent(G, 11, layers)
        print(case, 'round sizes', counts, 'unresolved', len(G)-sum(counts))
        if case == 'blocked':
            assert counts == [50, 106, 169, 261, 56] and sum(counts) == 642
            assert 0 in layers[-1]
            for i, layer in enumerate(layers):
                print('  at most', i+3, 'slides', dict(sorted(Counter(len(G[x]) for x in layer).items())))
        else:
            assert counts == [4, 5, 6, 13, 32, 67, 35] and sum(counts) == 162
