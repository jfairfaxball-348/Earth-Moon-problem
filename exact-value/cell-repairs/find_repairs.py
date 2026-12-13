"""Regenerate the labelled edit witnesses, including the nine-colour lower bound."""
import argparse
import json
import sys
from itertools import permutations
from pathlib import Path

from matchings import bipartite_matching, cell_pairings, defaults_for, tight_extension
from model import board

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from partitions import stable_partitions


def colour_attachment(position, cell, records, deletion):
    source = json.loads((HERE.parent.parent / "validation" / "sulanke.json").read_text())
    pages = [set(map(tuple, source[key])) for key in ("edges_part1", "edges_part2")]
    faces = ((0, 2, 3), (0, 1, 5))
    positions = (2, 4, 5)
    bridges = list(zip(positions, faces[0]))
    bridges.extend((position.index(i), v) for i, v in zip(positions, faces[1]))
    words = []
    for page, face in zip(pages, faces):
        candidates = []
        for blocks in stable_partitions(11, page):
            if len(blocks) != 4:
                continue
            base = [next(i for i, block in enumerate(blocks) if block & (1 << v))
                    for v in range(11)]
            for palette in permutations(range(4)):
                word = [palette[i] for i in base]
                if all(word[v] != i % 4 for i, v in zip(positions, face)):
                    candidates.append(word)
        words.append(candidates)
    edges = pages[0] | pages[1]
    for row in [*records.values(), deletion]:
        names = row["defaults"]
        seed_word = [names[c] for c in cell]
        for u, color in row.get("edits", []):
            seed_word[u] = color
        for u in row.get("delete", []):
            seed_word[u] = None
        for earth in words[0]:
            for moon in words[1]:
                colors = [names[4*a + b] for a, b in zip(earth, moon)]
                if (all(seed_word[u] != colors[v] for u, v in bridges)
                        and all(colors[u] != colors[v] for u, v in edges)):
                    row["attachment"] = [earth, moon]
                    break
            if "attachment" in row:
                break
        else:
            raise ValueError("No zero-edit extension to the Sulanke attachment")


def compute():
    position, cell, pages, buckets = board()
    adj = [set() for _ in cell]
    for u, v in pages[0] | pages[1]:
        adj[u].add(v)
        adj[v].add(u)
    matchings = {p: bipartite_matching(es, cell, p[0]) for p, es in buckets.items()}
    weights = {p: len(m) for p, m in matchings.items()}
    words = {}
    for k in range(9, 17):
        merges = 16 - k
        budget = 7 * merges - min(merges, 3) + int(k == 9)
        for pairs in cell_pairings(list(range(16)), merges, budget, weights):
            edges = [e for pair in pairs for e in matchings[pair]]
            names, defaults = defaults_for(pairs, cell)
            word = tight_extension(adj, defaults, edges, k)
            if word is not None:
                words[str(k)] = {"defaults": names,
                                 "edits": [[u, a] for u, a in enumerate(word) if a != defaults[u]]}
                break
        else:
            raise ValueError(f"No witness found at k={k}")

    pairs, = cell_pairings(list(range(16)), 7, 46, weights)
    names, defaults = defaults_for(pairs, cell)
    matching = [e for pair in pairs for e in matchings[pair]]
    fixed = set(range(len(cell))) - {v for e in matching for v in e}
    forced = None
    for v, neighbours in enumerate(adj):
        by_color = {defaults[u]: u for u in sorted(neighbours & fixed)}
        if len(by_color) == 9:
            forced = {"vertex": v, "fixed_neighbours": [by_color[i] for i in range(9)]}
            break
    if forced is None:
        raise ValueError("No forced rainbow neighbourhood")
    # A minimum cover in each two-cell graph follows by alternating reachability.
    cover = set()
    for pair in pairs:
        left = {i for i, a in enumerate(cell) if a == pair[0]}
        mates = dict((v, u) for u, v in matchings[pair])
        reached = left - set(mates.values())
        pending = list(reached)
        while pending:
            u = pending.pop()
            for v in adj[u]:
                if cell[v] != pair[1] or v in reached:
                    continue
                reached.add(v)
                if v in mates and mates[v] not in reached:
                    reached.add(mates[v])
                    pending.append(mates[v])
        cover.update((left - reached) | (reached - left))
    deletion = {"defaults": names, "matching": matching, "delete": sorted(cover), **forced}
    colour_attachment(position, cell, words, deletion)
    return {"colourings": words, "tight_nine": deletion}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    certificate = compute()
    lines = ['{', '  "colourings": {']
    for i, (k, data) in enumerate(certificate["colourings"].items()):
        suffix = "," if i + 1 < len(certificate["colourings"]) else ""
        lines.append(f'    "{k}": ' + json.dumps(data) + suffix)
    lines += ['  },', '  "tight_nine": ' + json.dumps(certificate["tight_nine"]), '}']
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
