"""Replay the literal receiver boards, clique-cut covers and three-edit census."""

import argparse
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path

import networkx as nx


def edge_set(rows):
    edges = frozenset(map(tuple, rows))
    assert len(edges) == len(rows)
    assert all(u < v for u, v in edges)
    return edges


def graph(n, edges):
    result = nx.Graph()
    result.add_nodes_from(range(n))
    result.add_edges_from(sorted(edges))
    return result


def check_pages(n, pages, rotations=None):
    assert not pages[0] & pages[1]
    for index, page in enumerate(pages):
        assert all(0 <= u < v < n for u, v in page)
        assert nx.is_planar(graph(n, page))
        if rotations is not None:
            rotation = nx.PlanarEmbedding()
            rotation.set_data({v: row for v, row in enumerate(rotations[index])})
            rotation.check_structure()
            assert {tuple(sorted(edge)) for edge in rotation.edges} == page
    return pages[0] | pages[1]


def normalized_words(n, edges, k=9):
    """Enumerate words with the eight-clique 0..7 assigned colours 0..7."""
    assert set(combinations(range(8), 2)) <= edges
    neighbors = graph(n, edges)
    word = list(range(8)) + [-1] * (n - 8)
    uncoloured = set(range(8, n))

    def saturation(vertex):
        return len({word[u] for u in neighbors[vertex] if word[u] >= 0})

    def extend():
        if not uncoloured:
            yield tuple(word)
            return
        vertex = min(uncoloured, key=lambda v: (-saturation(v), -neighbors.degree(v), v))
        forbidden = {word[u] for u in neighbors[vertex]}
        uncoloured.remove(vertex)
        for colour in range(k):
            if colour not in forbidden:
                word[vertex] = colour
                yield from extend()
        word[vertex] = -1
        uncoloured.add(vertex)

    yield from extend()


def same_colour_pairs(word):
    return frozenset((u, v) for u, v in combinations(range(len(word)), 2)
                     if word[u] == word[v])


def check_receiver(data, source_pages):
    core_pages = tuple(map(edge_set, data["core_pages"]))
    core = check_pages(18, core_pages)
    real, virtual, escape = (tuple(data[key]) for key in ("real", "virtual", "escape"))
    assert real in core and real not in source_pages[0] | source_pages[1]
    assert sum(len(old - core_page) for old, core_page in zip(source_pages, core_pages)) == 4
    assert all(core_page - old <= {real} for old, core_page in zip(source_pages, core_pages))
    receiver_pages = tuple(map(edge_set, data["receiver_pages"]))
    receiver = check_pages(19, receiver_pages)
    assert all(frozenset(e for e in page if e[1] < 18) == core_page
               for page, core_page in zip(receiver_pages, core_pages))
    final = check_pages(19, tuple(map(edge_set, data["pages"])), data["rotation"])
    additions = edge_set(data["added"])
    assert len(final) == 102 and final == receiver | additions and len(additions) == 2
    assert virtual not in final and escape not in final
    assert {int(c) for c in data["word"]} == set(range(9)) and len(data["word"]) == 19
    assert not (final | {virtual}) & same_colour_pairs(data["word"])
    assert next(normalized_words(19, final, k=8), None) is None

    # Count original 18-site words that admit an extension, once per word.
    before = after_receiver = after_final = 0
    receiver_neighbors = {u for u, v in receiver if v == 18}
    final_neighbors = {u for u, v in final if v == 18}
    for word in normalized_words(18, core | {virtual}):
        before += 1
        if len({word[v] for v in receiver_neighbors}) == 9:
            continue
        after_receiver += 1
        if any(word[u] == word[v] for u, v in additions if v < 18):
            continue
        if len({word[v] for v in final_neighbors}) < 9:
            assert word[escape[0]] == word[escape[1]]
            after_final += 1
    assert (before, after_receiver, after_final) == (
        data["initial_count"], data["receiver_count"], data["final_count"])

    completed = final | {virtual, escape}
    clique = data["completed_clique"]
    clique_edges = frozenset(combinations(clique, 2))
    assert clique == sorted(set(clique)) and len(clique) == 10
    assert clique_edges - final == {virtual, escape} and clique_edges <= completed

    # Any edge set meeting every K9 in this K10 has no common endpoint.
    # It therefore contains either disjoint edges or all edges of a triangle.
    cuts = [frozenset((a, b)) for a, b in combinations(sorted(clique_edges), 2)
            if not set(a) & set(b)]
    cuts += [frozenset(combinations(triple, 2)) for triple in combinations(clique, 3)]
    assert len(cuts) == 750
    words = data["cut_words"]
    assert all(len(word) == 19 and set(word) <= set("012345678") for word in words)
    conflicts = [completed & same_colour_pairs(word) for word in words]
    assert all(any(bad <= cut for bad in conflicts) for cut in cuts)
    print(f"19/102, {before} -> {after_receiver} -> {after_final} words; "
          f"escape {escape}; all {len(cuts)} clique cuts covered.")


def check_trades(pages, ports, record):
    target, virtual = ports[record["port"]], ports[1 - record["port"]]
    initial = list(pages)
    initial[record["page"]] |= {target}
    visited = set()
    words = record["words"]
    assert all(len(word) == 18 and set(word) <= set("012345678")
               and word[virtual[0]] != word[virtual[1]] for word in words)
    conflicts = list(map(same_colour_pairs, words))
    planar_states = 0

    @lru_cache(maxsize=None)
    def planar(page):
        return nx.is_planar(graph(18, page))

    @lru_cache(maxsize=None)
    def obstruction(page):
        if len(page) > 48:
            return page
        ok, witness = nx.check_planarity(graph(18, page), counterexample=True)
        assert not ok
        return frozenset(tuple(sorted(edge)) for edge in witness.edges)

    def visit(board, removed):
        nonlocal planar_states
        key = (*board, *removed)
        if key in visited:
            return
        visited.add(key)
        spare = 3 - sum(map(len, removed))
        for side, page in enumerate(board):
            if planar(page):
                continue
            if spare:
                for edge in sorted(obstruction(page) & (pages[side] - removed[side])):
                    child, deletions = list(board), list(removed)
                    child[side] = page - {edge}
                    deletions[side] |= {edge}
                    visit(tuple(child), tuple(deletions))
            return

        planar_states += 1
        union = board[0] | board[1]
        bad = next((bad for bad in conflicts if not bad & union), None)
        assert bad is not None
        for edge in sorted(bad):
            for side, page in enumerate(board):
                if edge in removed[side] or (not spare and not planar(page | {edge})):
                    continue
                child = list(board)
                child[side] |= {edge}
                visit(tuple(child), removed)

    visit(tuple(initial), (frozenset(), frozenset()))
    # A different planar obstruction oracle may use a different valid search tree.
    if nx.__version__ == "3.7":
        assert len(visited) == record["states"] and planar_states == record["planar_states"]
    print(f"Three edits, real port {target} on page {record['page']}: "
          f"{len(visited)} nodes, every planar node has a nine-word.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-trades", action="store_true", help="check the literal graphs only")
    args = parser.parse_args()
    data = json.loads(Path(__file__).with_name("certificate.json").read_text())
    source_pages = tuple(map(edge_set, data["source_pages"]))
    source = check_pages(18, source_pages)
    ports = tuple(map(tuple, data["source_ports"]))
    kernel = sorted(set(combinations(data["source_kernel"], 2)) - set(ports))
    assert len(source) == 94 and len(kernel) == 43 and set(kernel) <= source
    modes = {tuple(word[u] == word[v] for u, v in ports)
             for word in normalized_words(18, source)}
    assert modes == {(False, True), (True, False), (True, True)}
    assert len(data["deletion_words"]) == len(kernel)
    for edge, word in zip(kernel, data["deletion_words"]):
        assert len(word) == 18 and set(word) <= set("012345678")
        assert not ((source - {edge}) | set(ports)) & same_colour_pairs(word)
    print("Source 18/94: all three OR modes; 43 single kernel-edge deletion escapes.")
    for receiver in data["receivers"]:
        check_receiver(receiver, source_pages)
    if not args.skip_trades:
        assert {(record["port"], record["page"]) for record in data["trades"]} == {
            (0, 0), (0, 1), (1, 0), (1, 1)}
        for record in data["trades"]:
            check_trades(source_pages, ports, record)


if __name__ == "__main__":
    main()
