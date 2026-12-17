"""Exact table for separator vertices after all cheap moves to the sides."""
from fractions import Fraction
from math import comb


def cost(q, a, b, d):
    # Fix a forbidden colours and draw q-b available colours without replacement.
    return sum((Fraction(q * comb(q - a, i) * comb(a, q - b - i),
                         (i + 1) * comb(q, b))
                for i in range(min(d, q - b) + 1)), Fraction(0))


def main():
    for q in range(4, 13):
        print(f'q={q}: weight, number of ordered triples, max rate, first maximiser (a,b,d)')
        for w in range(1, q - 2):
            rows = {}
            for a in range(w + 1, q):
                for b in range(w + 1, q):
                    d = q - 1 + w - a - b
                    if d < 0:
                        continue
                    c = cost(q, a, b, d)
                    assert c == cost(q, b, a, d)
                    assert c < w
                    rows[a, b, d] = c
            assert len(rows) == comb(q - w - 1, 2)
            peak = max(rows.values())
            arg = min(t for t in rows if rows[t] == peak)
            print(w, len(rows), peak, arg)
            if q == 11 and w <= 2:
                by_d = [max(c for (a, b, d), c in rows.items() if d == i)
                        for i in range(q - 2 - w)]
                print("  rate by internal degree:", ' '.join(map(str, by_d)))
                if w == 2:
                    # s<=6 remaining after moving at most 6-s vertices.
                    for s in range(1, 7):
                        assert 2 * (6 - s) + s * max(by_d[:s]) < 11
    print('all reduced rates strictly below vertex weight')


if __name__ == '__main__':
    main()
