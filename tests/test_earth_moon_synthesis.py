"""Tests for the geometry-first synthesis engine and the exact fractional chromatic number."""

from fractions import Fraction
import json
import os
from pathlib import Path
import random
import sys
import tempfile
import unittest

try:
    import networkx as nx
except ModuleNotFoundError as exc:
    if exc.name != "networkx":
        raise
    raise unittest.SkipTest("requires the offline NetworkX dependency") from exc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import earth_moon_synthesis as synthesis  # noqa: E402
from tools.fractional_chromatic import fractional_chromatic, maximal_independent_sets  # noqa: E402


def checker():
    path = os.environ.get("EARTH_MOON_DRAT_TRIM")
    return path if path and Path(path).exists() else None


def cycle(n):
    return [(i, (i + 1) % n) for i in range(n)]


def sulanke():
    edges = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    edges += [(i, j) for i in range(6) for j in range(6, 11)]
    return 11, edges + [(6 + i, 6 + (i + 1) % 5) for i in range(5)]


class FractionalChromatic(unittest.TestCase):
    def test_known_values(self):
        grotzsch = cycle(5) + [(5 + i, (i + 1) % 5) for i in range(5)] + [(5 + i, (i - 1) % 5) for i in range(5)] \
            + [(5 + i, 10) for i in range(5)]
        petersen = cycle(5) + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
        for (n, edges), value in [((5, cycle(5)), Fraction(5, 2)), ((7, cycle(7)), Fraction(7, 3)),
                                  (sulanke(), Fraction(17, 2)), ((11, grotzsch), Fraction(29, 10)),
                                  ((10, petersen), Fraction(5, 2))]:
            result = fractional_chromatic(n, edges)
            self.assertTrue(result["exact"])
            self.assertEqual(result["lower"], value)

    def test_certificates_check_independently(self):
        n, edges = sulanke()
        result = fractional_chromatic(n, edges)
        graph = nx.Graph(edges)
        for members, _ in result["colouring"]:  # every set of the fractional colouring is independent
            self.assertFalse(any(graph.has_edge(u, v) for u in members for v in members if u < v))
        cover = [Fraction(0)] * n
        for members, value in result["colouring"]:
            for v in members:
                cover[v] += Fraction(value)
        self.assertTrue(all(c >= 1 for c in cover))
        sets = maximal_independent_sets(n, edges)
        brute = [s for s in range(1 << n) if not any(s >> u & 1 and s >> v & 1 for u, v in edges)]
        self.assertEqual(max(sum(result["weights"][v] for v in range(n) if s >> v & 1) for s in brute),
                         result["capacity"])
        self.assertTrue(all(any(s & ~m == 0 for m in sets) for s in brute))  # maximal sets cover all


class Synthesis(unittest.TestCase):
    def test_both_layers_are_straight_line_triangulations(self):
        rng = random.Random(4)
        for n in (8, 13, 18):
            geometries = [synthesis.Geometry(synthesis.random_points(n, rng)) for _ in range(2)]
            formula = synthesis.Formula(geometries)
            verdict, layers = formula.solve(30)
            formula.close()
            self.assertEqual(verdict, "SAT")
            for geometry, layer in zip(geometries, layers):
                self.assertEqual(len(layer), 3 * n - 6)
                self.assertTrue(geometry.drawn(layer))
                self.assertTrue(nx.check_planarity(nx.Graph(layer))[0])

    def test_colouring_clauses_and_core_exclusion_hold(self):
        rng = random.Random(9)
        n = 12
        formula = synthesis.Formula([synthesis.Geometry(synthesis.random_points(n, rng)) for _ in range(2)])
        stored = []
        for _ in range(15):
            verdict, layers = formula.solve(30)
            if verdict != "SAT":
                break
            union = set(layers[0]) | set(layers[1])
            for colouring in stored:  # every earlier colouring now has a monochromatic edge
                self.assertTrue(any(colouring[u] == colouring[v] for u, v in union))
            colouring = [rng.randrange(8) for _ in range(n)]
            stored.append(colouring)
            formula.forbid(colouring)
        verdict, layers = formula.solve(30)
        if verdict == "SAT":
            core = sorted(set(layers[0]) | set(layers[1]))[:10]
            formula.exclude(core)
            verdict, layers = formula.solve(30)
            if verdict == "SAT":
                self.assertFalse(set(core) <= set(layers[0]) | set(layers[1]))
        formula.close()

    def test_fold_constraint_bounds_the_fractional_chromatic_number(self):
        rng = random.Random(2)
        n, colours = 12, 3
        formula = synthesis.Formula([synthesis.Geometry(synthesis.random_points(n, rng)) for _ in range(2)],
                                    fold=2, colours=colours)
        verdict, layers = formula.solve(60)
        if verdict == "SAT":
            union = sorted(set(layers[0]) | set(layers[1]))
            folded = formula.last_fold
            self.assertTrue(all(len(c) == 2 for c in folded))
            self.assertTrue(all(not set(folded[u]) & set(folded[v]) for u, v in union))
            self.assertLessEqual(fractional_chromatic(n, union)["upper"], colours)
        formula.close()

    def test_seeded_synthesis_certifies_sulanke_at_eight_colours(self):
        if checker() is None:
            self.skipTest("requires the local DRAT checker")
        n, _ = sulanke()
        with tempfile.TemporaryDirectory() as scratch:
            seeds = Path(scratch) / "seeds.json"
            sulanke_file = json.loads((ROOT / "validation" / "sulanke.json").read_text())
            layers = [sulanke_file["edges_part1"], sulanke_file["edges_part2"]]
            seeds.write_text(json.dumps({"seeds": [{"id": "S", "n": n, "layers": layers}]}))
            outcome = synthesis.run(Path(scratch) / "out", 8, "seed:S", 0, 30, 1, str(seeds), checker=checker(),
                                    geometry_seconds=30, exclude_seeds=False)
            progress = json.loads((Path(scratch) / "out" / "progress.json").read_text())
            self.assertEqual(outcome, "DEADLINE")  # a control is never a breakthrough
            self.assertGreaterEqual(progress["certified"], 1)
            self.assertEqual(progress["found"][0]["status"], "CERTIFIED")
            self.assertFalse((Path(scratch) / "out" / "BREAKTHROUGH.json").exists())

    def test_seed_exclusion_keeps_the_seed_out_of_every_find(self):
        with tempfile.TemporaryDirectory() as scratch:
            seeds = Path(scratch) / "seeds.json"
            sulanke_file = json.loads((ROOT / "validation" / "sulanke.json").read_text())
            layers = [sulanke_file["edges_part1"], sulanke_file["edges_part2"]]
            seeds.write_text(json.dumps({"seeds": [{"id": "S", "n": 11, "layers": layers}]}))
            synthesis.run(Path(scratch) / "out", 8, "S", 0, 15, 3, str(seeds), checker=checker(),
                          geometry_seconds=15)
            progress = json.loads((Path(scratch) / "out" / "progress.json").read_text())
            seed = {tuple(sorted(e)) for layer in layers for e in layer}
            for entry in progress["found"]:
                self.assertFalse(entry["contains_seed"])
                union = json.loads((Path(entry["directory"]) / "graph.json").read_text())["edges"]
                self.assertFalse(seed <= {tuple(sorted(e)) for e in union})


if __name__ == "__main__":
    unittest.main()
