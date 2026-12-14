"""Finite tests of the face and cut reasoning on pages 2–3. No asymptotic inference."""
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('Run with assertions enabled.')


def edges(faces):
    return {tuple(sorted(pair)) for face in faces for pair in combinations(face, 2)}


def graph(n, E):
    G = [set() for _ in range(n)]
    for x, y in E:
        G[x].add(y)
        G[y].add(x)
    return G


def components(G, vertices):
    left = set(vertices)
    result = []
    while left:
        block = {left.pop()}
        queue = list(block)
        while queue:
            new = left & G[queue.pop()]
            left -= new
            block |= new
            queue.extend(new)
        result.append(block)
    return sorted(result, key=len, reverse=True)


def masks(indices):
    for k in range(len(indices)+1):
        yield from (set(u) for u in combinations(sorted(indices), k))


def repeats(G, S, P):
    return sum(max(0, len(G[y] & S)-1) for y in P)


def check(n, faces):
    V = set(range(n))
    E = edges(faces)
    assert len(E) == 3*n-6 and len(faces) == 2*n-4
    G = graph(n, E)
    tested = big = 0
    for S in masks(V):
        P = V-S
        if not P or not S:
            continue
        # An induced forest cannot disconnect the triangulation.
        AS, BP = components(G, S), components(G, P)
        if sum(len(G[a] & S) for a in S)//2 == len(S)-len(AS):
            assert len(BP) == 1
        payment = 0
        for A in AS:
            for B in BP:
                if len(A) < 2 or len(B) < 2:
                    continue
                crossing = sum(len(G[x] & B) for x in A)
                if not crossing:
                    continue
                mixed = [set(T) for T in faces if set(T) & A and set(T) & B]
                a = sum(len(T & A) == 2 for T in mixed)
                b = sum(len(T & B) == 2 for T in mixed)
                assert a >= min(3, len(A)) and b >= min(3, len(B))
                assert crossing == a+b
                payment += a
        R = repeats(G, S, P)
        assert R >= payment
        if len(AS[0]) >= 3 and len(BP[0]) >= 3:
            assert R >= 3
            if R <= 4:
                assert all(len(c) == 1 for c in AS[1:]+BP[1:])
            big += 1
        tested += 1
    return tested, big


def ring_band(first, second):
    for i in range(3):
        j = (i+1) % 3
        yield (first+i, first+j, second+i)
        yield (first+j, second+j, second+i)


def annulus():
    # Three nested triangles 0..2 (S), 3..5 (P), 6..8 (P).
    # The singleton 9 (S) caps the last triangle. Reverse the second
    # band for the second layer. All crossing edges are shared.
    outer = [(0, 1, 2), *ring_band(0, 3)]
    inner = [(6+i, 6+(i+1) % 3, 9) for i in range(3)]
    first = outer+list(ring_band(3, 6))+inner
    second = outer+list(ring_band(6, 3))+inner
    S = {0, 1, 2, 9}
    P = set(range(10))-S
    for faces in (first, second):
        check(10, faces)
        assert all(sum(set(e) <= set(f) for f in faces) == 2 for e in edges(faces))
    E = edges(first) | edges(second)
    assert edges(first) != edges(second)
    G = graph(10, E)
    assert repeats(G, S, P) == 3
    def misses(H):
        # Every tested independent subset could be one colour class.
        return min(sum(len(G[x] & P) for x in S-I)
                   for I in masks(S) if all(not (H[x] & I) for x in I))
    joined = graph(10, E | {(0, 9), (1, 9), (2, 9)})
    assert misses(G) == 4 and misses(joined) == 6
    print('Two distinct overlapping layers on ten sites, three repeats.')
    print('Smallest number of missed contacts before / after the star', misses(G), misses(joined))


if __name__ == '__main__':
    previous = run_path(str(Path(__file__).resolve().parents[1]/'twelve'/'first'/'verify.py'))
    for n, reps in previous['sphere_representatives']():
        trials = [check(n, faces) for faces in reps]
        print(n, 'vertices,', len(reps), 'triangulations, cuts / large sides',
              sum(a for a, _ in trials), sum(b for _, b in trials))
    annulus()
