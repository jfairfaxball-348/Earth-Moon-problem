"""Bipartite matchings and exact budget tests on a proposed cell grouping."""
def bipartite_matching(edges, cell, side):
    neighbours = {}
    for u, v in edges:
        if cell[u] != side:
            u, v = v, u
        neighbours.setdefault(u, []).append(v)
    mate = {}

    def augment(u, seen):
        for v in neighbours[u]:
            if v in seen:
                continue
            seen.add(v)
            if v not in mate or augment(mate[v], seen):
                mate[v] = u
                return True
        return False

    for u in sorted(neighbours):
        augment(u, set())
    return [(u, v) for v, u in sorted(mate.items())]


def cell_pairings(cells, merges, budget, weights):
    """All partitions into singletons and the specified number of pairs."""
    if not merges:
        if budget >= 0:
            yield ()
        return
    # At most three disjoint pairs have cost six; all other pairs cost >= 7.
    if len(cells) < 2*merges or budget < 7*merges - min(3, merges):
        return
    first, *tail = cells
    if len(cells) > 2*merges:
        yield from cell_pairings(tail, merges, budget, weights)
    for i, other in enumerate(tail):
        pair = first, other
        remaining = tail[:i] + tail[i+1:]
        for rest in cell_pairings(remaining, merges-1, budget-weights[pair], weights):
            yield (pair,) + rest


def defaults_for(pairs, cell):
    used = {v for pair in pairs for v in pair}
    groups = list(pairs) + [(v,) for v in range(16) if v not in used]
    names = {v: j for j, group in enumerate(groups) for v in group}
    return [names[v] for v in range(16)], [names[v] for v in cell]


def tight_extension(adj, defaults, matching, k):
    """Colour with exactly one change per matched edge and all other vertices fixed."""
    full = (1 << k) - 1
    domains = [1 << color for color in defaults]
    mates = {}
    for u, v in matching:
        domains[u] = domains[v] = full
        mates[u], mates[v] = v, u

    def search(domains, queue):
        while queue:
            u = queue.pop()
            allowed = domains[u]
            if not allowed:
                return None
            if not allowed & (1 << defaults[u]) and u in mates:
                v = mates[u]
                new = domains[v] & (1 << defaults[v])
                if new != domains[v]:
                    domains[v] = new
                    queue.append(v)
            if allowed.bit_count() == 1:
                for v in adj[u]:
                    if domains[v] & allowed:
                        domains[v] &= ~allowed
                        queue.append(v)
        undecided = [u for u, allowed in enumerate(domains) if allowed.bit_count() > 1]
        if not undecided:
            return [allowed.bit_length()-1 for allowed in domains]
        u = min(undecided, key=lambda v: (domains[v].bit_count(), v))
        choices = domains[u]
        while choices:
            choice = choices & -choices
            choices ^= choice
            child = domains.copy()
            child[u] = choice
            answer = search(child, [u])
            if answer is not None:
                return answer
        return None

    return search(domains, list(range(len(domains))))
