"""Random test of Lemma 20 (a) to (e), with smaller numbers.

p independent sets in place of 4, and low vertices of degree at most D + p in place of 8 + 4. The proof of
these parts uses nothing else about G, so any graph will do. For each graph all choices of the p sets are
compared, and the lemma is tested on each choice that leaves the fewest edges and then the fewest vertices.
In (e) the bounds that need Theorem 16 are left out."""
import itertools, random, sys, time

def best_choices(n, adj, high, p):
    """all ways to put the vertices into p independent sets and a rest R without high vertices, with e(R), |R| least"""
    best, found, place = [(10 ** 9, 0)], [], [None] * n
    order = sorted(range(n), key=lambda v: (v not in high, -len(adj[v])))
    def go(i, edges, size, used):
        if (edges, size) > best[0]: return
        if i == n:
            if (edges, size) < best[0]: best[0] = (edges, size); found.clear()
            found.append(place[:]); return
        v = order[i]
        for j in range(min(used + 1, p)):
            if all(place[u] != j for u in adj[v]):
                place[v] = j; go(i + 1, edges, size, max(used, j + 1)); place[v] = None
        if v not in high:
            d = sum(place[u] == 'R' for u in adj[v])
            place[v] = 'R'; go(i + 1, edges + d, size + 1, used); place[v] = None
    go(0, 0, 0, 0)
    return found

def component(v, allowed, adj):
    seen, todo = {v}, [v]
    while todo:
        for u in adj[todo.pop()]:
            if u in allowed and u not in seen: seen.add(u); todo.append(u)
    return seen

def test(n, adj, high, p, D, count):
    for place in best_choices(n, adj, high, p):
        R = {v for v in range(n) if place[v] == 'R'}
        lowY = {v for v in range(n) if v not in R and v not in high}
        I = [{v for v in range(n) if place[v] == j} for j in range(p)]
        dR = [len(adj[v] & R) for v in range(n)]
        for v in R:
            assert all(adj[v] & X for X in I) and dR[v] <= D, 'a'
            for j in range(p):
                if len(adj[v] & I[j]) == 1:
                    u, = adj[v] & I[j]
                    if u in high: continue
                    assert all(adj[u] & I[i] for i in range(p) if i != j) and dR[v] < dR[u] <= D + 1, 'b'
                    count['b'] += 1
                    for z in R:
                        if z != v and adj[z] & I[j] == {u} and dR[v] + dR[z] >= D - 1:
                            assert z in adj[v], 'c'
                            count['c'] += 1
            if dR[v] == D:
                T = component(v, lowY | {v}, adj)
                Y = set(range(n)) - R | {v}
                assert all(len(adj[t]) == D + p and len(adj[t] & Y) == p for t in T), 'd'
                complete = len(T) == p + 1 and all(len(adj[t] & T) == p for t in T)
                # for p = 2, T can also be a longer odd cycle without edges to high vertices
                if p >= 3: assert complete or sum(len(adj[t] & high) for t in T) >= p, 'd'
                count['d: complete' if complete else 'd: tree'] += 1
                if len(T) > 1 and not complete: count['d: tree with several vertices'] += 1
                for w in R:
                    if w != v and dR[w] == D:
                        for t in adj[v] & lowY:
                            Theta = component(t, lowY, adj)
                            if adj[w] & Theta:
                                assert adj[w] & Theta == adj[v] & Theta and w in adj[v], 'e'
                                count['e'] += 1

def random_graph(rng, n, h, p, D):
    """h high vertices of any degree, p-colourable among themselves; the others get degree at most D + p, mostly equal"""
    adj = [set() for _ in range(n)]
    high = set(range(h)); colour = [rng.randrange(p) for _ in range(h)]
    pairs = list(itertools.combinations(range(n), 2)); rng.shuffle(pairs)
    # some graphs start with a clique, so that the rest needs many edges
    if rng.random() < .8:
        k = rng.choice([D + p - 1, D + p, D + p + 1]); C = set(rng.sample(range(n), min(n, k)))
        pairs.sort(key=lambda e: not (e[0] in C and e[1] in C))
    for u, v in pairs:
        if u in high and v in high:
            if colour[u] == colour[v] or rng.random() < .3: continue
        if any(x not in high and len(adj[x]) >= D + p for x in (u, v)): continue
        if rng.random() < .03: continue
        adj[u].add(v); adj[v].add(u)
    return adj, high

if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 50
    rng = random.Random(20); start = time.time(); graphs = 0
    count = dict.fromkeys(['b', 'c', 'd: complete', 'd: tree', 'd: tree with several vertices', 'e'], 0)
    while time.time() - start < seconds:
        p, D = rng.choice([(2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 2), (4, 3)])
        n, h = rng.randint(D + p + 1, 10), rng.randint(0, 3)
        adj, high = random_graph(rng, n, h, p, D)
        test(n, adj, high, p, D, count); graphs += 1
    print(f'{graphs} graphs, no violation; cases tested:', ', '.join(f'{k}: {v}' for k, v in count.items()))
