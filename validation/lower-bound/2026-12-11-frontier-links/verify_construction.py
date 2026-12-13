"""Check the frame substitutions, their actual drawings, and the order-62 target."""
import argparse
from collections import Counter, defaultdict
import gzip
from itertools import combinations
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

import networkx as nx

from face_formula import edges_of_frame, write as write_saturated_formula
from verify_links import check_reduction, graph_digest, require, verify_case

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "tools"))
from check_rotation import check
from earth_moon_frontier import load_candidate


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def pentagon(n, edges, triple):
    g = nx.empty_graph(n)
    g.add_edges_from(edges)
    a, b, c = triple
    outside = set(g[a]) - set(triple)
    for v in triple:
        require(set(g[v]) == outside | (set(triple) - {v}), "triangle is not a true-twin class subset")
    cycle = [a, b, c, n, n + 1]
    result = edges - set(combinations(sorted(triple), 2))
    result.update(tuple(sorted((u, v))) for u, v in zip(cycle, cycle[1:] + cycle[:1]))
    result.update((u, v) for u in outside for v in [n, n + 1])
    return n + 2, result


def check_word(n, edges, word, k):
    require(len(word) == n and len(set(word)) == k and all(type(v) is int for v in word),
            "invalid colouring alphabet")
    require(all(word[u] != word[v] for u, v in edges), "monochromatic edge")


def rotations(n, pages, rotations):
    require(len(pages) == len(rotations) == 2, "expected two pages")
    union = set()
    for raw, orders in zip(pages, rotations):
        es = set(map(tuple, raw))
        require(len(es) == len(raw) and not es & union, "edge repeated")
        require(all(0 <= u < v < n for u, v in es), "invalid edge labels")
        union |= es
        g = nx.empty_graph(n)
        g.add_edges_from(es)
        require(set(orders) == set(map(str, range(n))), "missing rotation")
        for v in g:
            row = orders[str(v)]
            require(len(row) == len(set(row)) and set(row) == set(g[v]), "invalid rotation")
        for component in nx.connected_components(g):
            if len(component) <= 1:
                continue
            labels = {u: i for i, u in enumerate(sorted(component))}
            edges = [(labels[u], labels[v]) for u, v in es if u in component]
            order = {str(labels[u]): [labels[v] for v in orders[str(u)]] for u in component}
            check(len(labels), edges, order)
        require(nx.check_planarity(g)[0], "independent planarity check failed")
    return union


def check_expansions():
    d = load_candidate("B-43-236")
    base = set(d["edges"])
    g = nx.Graph(sorted(base))
    groups = defaultdict(list)
    for v in sorted(g):
        groups[frozenset({v} | set(g[v]))].append(v)
    cases = read("43-expansions.json")
    options = cases["options"]
    require(sorted(options) == sorted(s[:3] for s in groups.values() if len(s) >= 3),
            "incomplete or duplicated twin class")
    proofs = {tuple(case["choice"]): case["proof"] for case in cases["cases"]}
    counts = Counter()
    for size in range(len(options) + 1):
        for indices in combinations(range(len(options)), size):
            n, edges = 43, base
            for i in indices:
                n, edges = pentagon(n, edges, options[i])
            if len(edges) > 6*n - 12:
                counts["global Euler"] += 1
                continue
            proof = proofs.pop(indices)
            if "density" in proof:
                sites = set(proof["density"])
                require(sites <= set(range(n)) and len(sites) >= 3, "invalid Euler support")
                require(sum(u in sites and v in sites for u, v in edges) > 6*len(sites) - 12,
                        "induced Euler inequality did not fail")
                counts["induced Euler"] += 1
            else:
                verify_case(dict(n=n, edges=sorted(edges), proof=proof, sha256=graph_digest(n, edges)))
                counts["small obstruction"] += 1
    require(not proofs and sum(counts.values()) == 128, "family coverage differs")
    print("Verified all 128 expansions:", dict(counts))


def check_target():
    source = load_candidate("B-56-303")
    d = read("target-62.json")
    n, edges = 56, set(source["edges"])
    for triple in d["substitutions"]:
        n, edges = pentagon(n, edges, triple)
    require(n == d["num_vertices"] == 62 and len(edges) == 351 and sorted(edges) ==
            list(map(tuple, d["edges"])), "expanded target differs")
    check_word(n, edges, d["coloring"], 10)
    drawn = rotations(n, d["partial_layers"], d["partial_rotations"])
    require(drawn <= edges and edges - drawn == set(map(tuple, d["missing"])), "wrong partial split")
    colours = len(set(d["partial_nine_word"]))
    require(colours <= 9, "partial drawing exceeds nine colours")
    check_word(n, drawn, d["partial_nine_word"], colours)
    check_two_folds(edges)
    print(f"Order {n}: verified ten-word and {colours}-colour partial drawing on {len(drawn)}/{len(edges)} edges")
    return n, edges


def check_two_folds(edges):
    # Retain the original labels at this step so all new contacts can be
    # checked directly against the six-port drawing.
    for a, b, q in [(0, 23, [10, 18, 20, 21, 22, 24, 25]),
                    (1, 46, [33, 41, 43, 44, 45, 47, 48])]:
        require((a, b) not in edges and all((u, v) in edges for u, v in combinations(q, 2))
                and all(tuple(sorted((u, v))) in edges for u in (a, b) for v in q), "invalid forced fold")
        edges = {tuple(sorted(a if u == b else u for u in edge)) for edge in edges if not set(q).intersection(edge)}
    sites = {*range(10), 56, 57}
    require(sum(u in sites and v in sites for u, v in edges) == 61, "wrong two-fold Euler obstruction")


LEFT = {10, 18, 20, 21, 22, 23, 24, 25}
RIGHT = {33, 41, 43, 44, 45, 46, 47, 48}


def check_contacts(g, frame, clique):
    require(frame <= set(g) and not frame & clique and len(clique) == 8 and
            g.subgraph(clique).size() == 28, "expected an exterior eight-clique")
    rows = [set(g[v]) & frame for v in clique]
    require(all(rows), "missing frame contact")
    return {next(iter(row)) for row in rows if len(row) == 1}


def check_reroute():
    source = load_candidate("B-56-303")
    packet = json.loads((REPO / source["provenance"]["source"]).read_text(encoding="utf-8"))
    target = read("rerouted-62.json")
    parent = set(map(tuple, read("target-62.json")["edges"]))
    E = set(map(tuple, target["edges"]))
    keep = {*range(10), 56, 57}
    rebuilt = {e for e in parent if set(e) <= keep}
    for arm, extra, omitted in zip(packet["rank_arms"], [(58, 59), (60, 61)], target["omitted"], strict=True):
        p = arm["probe"]
        tips = (2, 4) if p == 0 else (3, 5)
        D = set(arm["donor"]) | set(extra)
        donor = nx.Graph([e for e in E if set(e) <= D])
        require(all(len(set(q) & set(omitted)) >= 2 for clique in nx.find_cliques(donor)
                    for q in combinations(clique, 8)), "an eight-clique lacks two omitted spokes")
        rebuilt.update(e for e in parent if set(e) <= D)
        for v in D:
            rebuilt.update(tuple(sorted((v, u))) for u in (tips if v in omitted else [p]))
        head, middle, leaf = [arm["rank"][k] for k in ("head", "mid", "leaf")]
        require((len(head), len(middle), len(leaf)) == (9, 8, 7) and
                len(set(head + middle + leaf)) == 24, "wrong donor decomposition")
        for block, rest in [(head, middle + leaf + list(extra)), (middle, leaf + list(extra))]:
            required = {tuple(sorted(e)) for e in combinations(block, 2)}
            required.discard(tuple(sorted(block[:2])))
            require(required <= E and all(any(tuple(sorted((v, u))) in E for u in block[:2])
                                          for v in rest), "incomplete palette implication")
        # The final nine sites induce K4 joined to C5. They need seven colours.
        H = nx.Graph([e for e in E if set(e) <= set(leaf) | set(extra)])
        universal = {v for v in H if H.degree(v) == 8}
        require(len(universal) == 4 and nx.is_isomorphic(H.subgraph(set(H) - universal), nx.cycle_graph(5)),
                "incorrect final donor block")
    require(len(E) == len(target["edges"]) == 353 and E == rebuilt, "incorrect rerouted graph")
    frame = nx.Graph([e for e in E if set(e) <= keep])
    _, expected = edges_of_frame("Ehfw")
    # Only compare the body through isomorphism. Check the six fixed ports literally.
    body = keep - set(range(6))
    require(nx.is_isomorphic(frame.subgraph(body), nx.Graph([e for e in expected if e[0] >= 6]))
            and all(frame.has_edge(v, w) for v in range(6) for w in body)
            and {e for e in E if e[1] < 6} == {e for e in expected if e[1] < 6}, "wrong routing frame")
    check_word(62, E, target["coloring"], 10)
    drawn = rotations(62, target["partial_layers"], target["partial_rotations"])
    require(drawn <= E and len(drawn) == 332 and sorted(E - drawn) == list(map(tuple, target["missing"])),
            "rerouted partial split differs")
    check_word(62, drawn, target["partial_word"], 8)
    with gzip.open(HERE / "rerouted-deletions.json.gz", "rt", encoding="ascii") as handle:
        deletions = json.load(handle)
    require(len(deletions) == len(E) and {tuple(edge) for edge, _ in deletions} == E,
            "incomplete edge-deletion coverage")
    for pair, word in deletions:
        edge = tuple(pair)
        check_word(62, E - {edge}, word, 9)
        require(word[edge[0]] == word[edge[1]], "deletion word misses its conflict")
    g = nx.Graph(sorted(E))
    require(len(keep) == 12 and g.subgraph(keep).size() == 57, "wrong frame density")
    require(check_contacts(g, keep, LEFT) == {0} and check_contacts(g, keep, RIGHT) == {1},
            "common-isolate obstruction differs")
    print("Rerouted 62/353: exact ten, all 353 deletion words, 332 edges drawn, no planar split")


def check_connected_frame(n, edges, choice):
    require((n, len(edges)) == (64, 367), "wrong remaining expansion")
    if choice == (1, 2, 5, 6):
        frame = {0, 1, *range(10, 18), 56, 57}
        clique = set(range(2, 10))
        expected = (12, 59)
    elif sum(1 <= i <= 4 for i in choice) == 2:
        frame = {*range(33), *range(56, 62)}
        clique = RIGHT
        expected = (39, 220)
    else:
        frame = {*range(10), *range(33, 58), *range(60, 64)}
        clique = LEFT
        expected = (39, 220)
    g = nx.Graph(sorted(edges))
    check_contacts(g, frame, clique)
    m = g.subgraph(frame).size()
    require((len(frame), m) == expected and m > 6*len(frame) - 15,
            "insufficient edges to force both layers connected")
    return f"connected {len(frame)}"


def check_more_expansions():
    with gzip.open(HERE / "56-expansions.json.gz", "rt", encoding="ascii") as handle:
        record = json.load(handle)
    base = set(load_candidate("B-56-303")["edges"])
    options = record["options"]
    groups = defaultdict(list)
    g = nx.Graph(sorted(base))
    for v in sorted(g):
        groups[frozenset({v} | set(g[v]))].append(v)
    require(sorted(options) == sorted(s[:3] for s in groups.values() if len(s) >= 3), "wrong 56-family")
    proofs = {tuple(c["choice"]): c["proof"] for c in record["cases"]}
    counts = Counter()
    for k in range(len(options) + 1):
        for choice in combinations(range(len(options)), k):
            n, edges = 56, base
            for i in choice:
                n, edges = pentagon(n, edges, options[i])
            slack = 6*n - 12 - len(edges)
            if slack < 0:
                counts["global Euler"] += 1
                continue
            proof = proofs.pop(choice)
            if proof:
                counts[check_reduction(n, edges, proof)] += 1
            elif slack == 1:
                G = nx.Graph(sorted(edges))
                weak = [e for e in edges if len(set(G[e[0]]) & set(G[e[1]])) < 2]
                require(len({v for e in weak for v in e}) > 4, "no quadrilateral contradiction")
                counts["quadrilateral"] += 1
            else:
                counts[check_connected_frame(n, edges, choice)] += 1
    require(not proofs and sum(counts.values()) == 512 and counts["connected 39"] == 18
            and counts["connected 12"] == 1,
            "56-family coverage differs")
    print("56-family:", dict(counts))


def proof_against_nine(n, edges, checker):
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        cnf = base / "non9.cnf"
        proof = base / "non9.drat"
        for path in [cnf, proof]:
            with gzip.open(HERE / ("target-62" + path.suffix + ".gz"), "rb") as src, path.open("wb") as out:
                shutil.copyfileobj(src, out)
        rows = cnf.read_text(encoding="ascii").splitlines()
        head = rows.pop(0).split()
        require(head == ["p", "cnf", str(9*n), str(len(rows))], "invalid CNF header")
        pins = []
        for row in rows:
            values = list(map(int, row.split()))
            require(values[-1] == 0 and all(1 <= abs(z) <= 9*n for z in values[:-1]), "invalid literal")
            terms = values[:-1]
            decoded = [divmod(abs(z) - 1, 9) for z in terms]
            if len(terms) == 1 and terms[0] > 0:
                pins.extend(decoded)
            elif len(terms) == 9 and min(terms) > 0:
                require(len({v for v, c in decoded}) == 1 and len({c for v, c in decoded}) == 9,
                        "invalid palette clause")
            else:
                require(len(terms) == 2 and max(terms) < 0, "unexpected clause type")
                (u, a), (v, b) = decoded
                require((u == v and a != b) or (a == b and tuple(sorted((u, v))) in edges),
                        "invalid incompatibility clause")
        require(len({v for v, c in pins}) == len({c for v, c in pins}) == len(pins)
                and all(tuple(sorted((u, v))) in edges for (u, _), (v, _) in combinations(pins, 2)),
                "symmetry pins must give a clique distinct colours")
        # Every proper nine-word, after renaming the pinned clique colours,
        # would satisfy every clause checked above.
        replay_drat(checker, cnf, proof)
    print("Order 62: independent CNF semantics and DRAT replay verified non-nine-colourability")


def replay_drat(checker, cnf, proof):
    result = subprocess.run([str(checker.resolve()), str(cnf), str(proof), "-I"],
                            capture_output=True, text=True, check=False)
    require(result.returncode == 0 and "s VERIFIED" in result.stdout.splitlines(),
            "external DRAT replay failed for " + cnf.name)


def saturated_frame_proof(checker):
    with TemporaryDirectory() as tmp:
        cnf = Path(tmp) / "saturated-14.cnf"
        proof = cnf.with_suffix(".drat")
        write_saturated_formula(cnf)
        with gzip.open(HERE / "saturated-14.drat.gz", "rb") as src, proof.open("wb") as out:
            shutil.copyfileobj(src, out)
        replay_drat(checker, cnf, proof)
    print("Order 14: saturated frame nonbiplanarity proof verified")


def main():
    if not __debug__:
        raise SystemExit("Run without -O for the repository rotation checker")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drat-trim", type=Path)
    args = parser.parse_args()
    check_expansions()
    check_more_expansions()
    for frame in read("native-frames.json"):
        n, edges = edges_of_frame(frame["code"])
        require(n == frame["n"] and rotations(n, frame["pages"], frame["rotations"]) == edges,
                "frame drawing differs")
        check_word(n, edges, frame["word8"], 8)
        print(f"Native frame {n}/{len(edges)} verified")
    n, edges = check_target()
    check_reroute()
    partial = read("frame-13-partial.json")
    order, full = edges_of_frame(partial["code"])
    drawn = rotations(order, partial["pages"], partial["rotations"])
    require(drawn < full and full - drawn == set(map(tuple, partial["missing"])) == {(6, 10)},
            "13/65 frame partial split differs")
    if args.drat_trim:
        proof_against_nine(n, edges, args.drat_trim)
        saturated_frame_proof(args.drat_trim)


if __name__ == "__main__":
    main()
