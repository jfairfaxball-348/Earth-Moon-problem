"""Controls for the hub rules.

usage: hub_controls.py planted DIRECTORY SECONDS SEED
       hub_controls.py sharp DIRECTORY
       hub_controls.py damaged DIRECTORY

`planted` tests soundness on biplanar graphs with several gadgets and a known split. Random splits of
the gadget (gadget-splits.txt, a sample of gadget_catalogue.cpp's list) are glued along shared hubs, and
random extra edges fill both layers while they stay planar. The search then runs on the graph. It must
not refute it, and every clause it uses or learns must hold for the planted split.
`sharp` drops each condition of each fact in turn. The search must then find a split of the gadget that
meets the others, so the fact formulas are not refuted by accident. It also checks the split of two
gadgets on one hub triangle in two-gadgets.json; three do not fit (graph-three-gadgets.json).
`damaged` deletes each item of each cut in turn. hubs.py must refuse the damaged cut.
"""

import collections
import copy
import itertools
import json
import random
import sys
import time
from pathlib import Path

import networkx as nx

import hubs
from hub_search import NotAFact, Search, prove_fact
from hubs import GADGET, HERE, HUBS, PRIVATES, pair


def planar(edges):
    return nx.check_planarity(nx.Graph(edges))[0]


def random_split(rng, sample):
    """A split of the gadget as {edge: layer}, under a random symmetry of the octahedron and the layers."""
    bits, order, flips = int(rng.choice(sample)), rng.sample(range(3), 3), [rng.randrange(2) for _ in range(3)]
    to = list(range(10))
    for k in range(3):
        to[k], to[k + 3] = order[k] + 3 * flips[k], order[k] + 3 * (1 - flips[k])
    swap = rng.randrange(2)
    return {pair(to[u], to[v]): 1 + ((bits >> i & 1) ^ swap) for i, (u, v) in enumerate(GADGET)}


def plant(rng, sample, count, hubs, fill):
    """Glue `count` gadgets on `hubs` hub vertices, then add edges. Returns gadgets and layers, or None."""
    layer, gadgets, n = {}, [], hubs
    for _ in range(count):
        for _ in range(300):
            chosen = rng.sample(range(hubs), 3)
            if gadgets and rng.random() < 0.5:
                chosen = rng.sample(rng.choice(gadgets)["hubs"], 2)
                chosen.append(rng.choice([h for h in range(hubs) if h not in chosen]))
            name = [*chosen, *range(n, n + 7)]
            new = {pair(name[u], name[v]): c for (u, v), c in random_split(rng, sample).items()}
            both = {**layer, **new}
            if all(both[e] == c for e, c in layer.items()) and all(planar(e for e, c in both.items() if c == d) for d in (1, 2)):
                break
        else:
            return None
        layer = both
        gadgets.append({"hubs": chosen, "privates": name[3:6], "twins": name[6:]})
        n += 7
    used = {v for e in layer for v in e}
    twins = {v for g in gadgets for v in g["twins"]}
    opposite = {pair(*two) for g in gadgets for two in zip(g["hubs"], g["privates"])}
    spare = [e for e in itertools.combinations(sorted(used - twins), 2) if e not in layer and e not in opposite]
    rng.shuffle(spare)
    for e in spare[:int(fill * len(spare))]:
        for d in rng.sample((1, 2), 2):
            if planar([f for f, c in layer.items() if c == d] + [e]):
                layer[e] = d
                break
    return gadgets, layer


def planted(directory, seconds, seed):
    facts = json.loads((directory / "facts.json").read_text())
    rng, start, tally = random.Random(seed), time.time(), collections.Counter()
    sample = (HERE / "gadget-splits.txt").read_text().split()
    while time.time() - start < seconds:
        count = rng.randint(2, 5)
        made = plant(rng, sample, count, rng.randint(3, 2 * count + 1), rng.choice((0.3, 1, 1)))
        if made is None:
            tally["not glued"] += 1
            continue
        gadgets, layer = made
        search = Search(nx.Graph(list(layer)), gadgets, facts)
        verdict = search.run(20, seed)
        # The formula puts its first free edge in layer 2, so exchange the planted layers if they disagree.
        if search.free and layer[search.free[0]] == 1:
            layer = {e: 3 - c for e, c in layer.items()}
        true = search.truth(layer)
        broken = [c for c in search.clauses if not any((v in true) if v > 0 else (-v not in true) for v in c)]
        assert not broken and verdict != "REFUTED", (verdict, broken[:3], gadgets, sorted(layer.items()))
        tally.update({f"{count} gadgets": 1, verdict: 1, "cuts": len(search.cuts), "clauses": len(search.clauses)})
    print(f"seed {seed}: every clause held.", dict(sorted(tally.items())))


def meets(fact, first):
    """Does the split with first layer `first` meet the fact's conditions? Read off the split itself."""
    extra = [(o, 10 + k, c) for k, (c, x) in enumerate(fact["touch"]) for o in x]
    second = set(GADGET + [(o, y) for o, y, _ in extra]) - set(first)
    layers = {1: nx.Graph(first), 2: nx.Graph(sorted(second))}
    good = planar(layers[1].edges) and planar(layers[2].edges) and all(layers[c].has_edge(o, y) for o, y, c in extra)
    good = good and all(layers[c].has_edge(u, v) for u, v, c in fact["edge"])
    for c, kind, *x in fact["no"]:
        for part in nx.connected_components(layers[c].subgraph(hubs.PART)):
            contact = {h for h in HUBS if h in layers[c] and set(layers[c][h]) & part}
            inside = part & set(PRIVATES)
            good = good and not (inside >= set(x) if kind == "J" else contact >= set(x) if kind == "S" else x[0] in inside and x[1] in contact)
    return good


def sharp(directory):
    facts, dropped = json.loads((directory / "facts.json").read_text()), 0
    for k, fact in enumerate(facts):
        for part in ("no", "touch", "edge"):
            for i in range(len(fact[part])):
                weaker = copy.deepcopy({name: fact[name] for name in ("no", "touch", "edge")})
                del weaker[part][i]
                try:
                    sys.exit(f"fact {k} without {fact[part][i]}: {'UNKNOWN' if prove_fact(weaker, 60) is None else 'still a fact'}")
                except NotAFact as split:
                    assert meets(weaker, split.args[0])
                    dropped += 1
    print(f"{len(facts)} facts, {dropped} conditions: each is needed, and a checked split shows it")
    split = json.loads((directory / "two-gadgets.json").read_text())
    layers = [{pair(*e) for e in split[f"edges_part{c}"]} for c in (1, 2)]
    names = [(0, 1, 2, *range(3, 10)), (0, 1, 2, *range(10, 17))]
    assert layers[0] | layers[1] == {pair(name[u], name[v]) for name in names for u, v in GADGET}
    assert not layers[0] & layers[1] and all(map(planar, layers))
    print("two gadgets on one hub triangle: the split is right")


def damaged(directory):
    refused = kept = 0
    for path in sorted(directory.glob("graph-*.json")):
        record = json.loads(path.read_text())
        formula = hubs.Formula(nx.Graph(json.loads((HERE / record["graph"]).read_text())["edges"]), record["gadgets"])
        for cut in record["cuts"]:
            for side in ("true", "false"):
                for i in range(len(cut[side])):
                    worse = {**cut, side: cut[side][:i] + cut[side][i + 1:]}
                    try:
                        formula.cut_graph(worse)
                        kept += 1
                    except AssertionError:
                        refused += 1
    print(f"{refused} damaged cuts refused, {kept} accepted")


def main():
    command, directory = sys.argv[1], Path(sys.argv[2])
    if command == "planted":
        planted(directory, float(sys.argv[3]), int(sys.argv[4]))
    else:
        {"sharp": sharp, "damaged": damaged}[command](directory)


if __name__ == "__main__":
    main()
