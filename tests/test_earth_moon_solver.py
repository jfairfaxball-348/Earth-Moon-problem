import base64
import gzip
import itertools
from pathlib import Path
import tempfile
import unittest

from tools import earth_moon_certificate as evidence
from tools import earth_moon_frontier as frontier


class TestEarthMoonEvidence(unittest.TestCase):
    def test_inventory_decodes_multiple_inline_packets(self):
        try:
            from tools.earth_moon_inventory import read_records
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "packets.md"
            packets = [base64.b64encode(gzip.compress(raw)).decode("ascii")
                       for raw in (b'{"n": 10}', b'{"n": 20}\n{"n": 30}\n')]
            path.write_text("```text\n" + "\n".join(packets) + "\n```\n", encoding="utf-8")
            decoded = list(read_records(path))
            self.assertEqual(decoded, [("fence 1/packet 1", {"n": 10}),
                                       ("fence 1/packet 2", [{"n": 20}, {"n": 30}])])

    def test_inventory_excludes_a_literal_seven_clique_with_three_common_neighbors(self):
        try:
            import networkx as nx
            from tools.earth_moon_inventory import quick_screen
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        edges = sorted([*itertools.combinations(range(7), 2), *itertools.product(range(7), range(7, 10))])
        data = {"num_vertices": 10, "edges": edges}
        reason, vertices = quick_screen(data, nx.Graph(edges))
        self.assertEqual(reason, "literal K7 joined to three vertices")
        self.assertEqual(vertices, [list(range(7)), list(range(7, 10))])

    def test_frontier_uses_full_original_label_targets(self):
        expected = {"B-43-236": (43, 236, [116, 112]), "B-56-303": (56, 303, [140, 154]),
                    "C-55-312": (55, 312, [148, 149]), "A-65-368": (65, 368, [])}
        for name, (n, m, page_sizes) in expected.items():
            with self.subTest(name=name):
                data = frontier.load_candidate(name)
                self.assertEqual(data["num_vertices"], n)
                self.assertEqual(len(data["edges"]), m)
                self.assertEqual(list(map(len, data.get("partial_layers", []))), page_sizes)
                self.assertEqual(evidence.check_colouring(n, data["edges"], data["coloring"], 10), 10)

    def test_colour_core_decision_matches_brute_force(self):
        try:
            from pysat.solvers import Glucose4
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        pairs = list(itertools.combinations(range(4), 2))
        for size in range(len(pairs) + 1):
            for edges in itertools.combinations(pairs, size):
                for k in (2, 3):
                    _, clauses, _, peeled = evidence.colour_formula(4, edges, k)
                    truth = any(all(word[u] != word[v] for u, v in edges)
                                for word in itertools.product(range(k), repeat=4))
                    self.assertEqual(len(peeled), len(set(peeled)))
                    with Glucose4(bootstrap_with=clauses) as solver:
                        self.assertEqual(solver.solve(), truth, (edges, k))

    def test_components_and_isolates_in_rotation_replay(self):
        n, edges = 5, ((0, 1), (2, 3))
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "layers.json"
            data = {"num_vertices": n, "edges_part1": edges, "edges_part2": [],
                    "rotations": [{"0": [1], "1": [0], "2": [3], "3": [2], "4": []},
                                  {str(v): [] for v in range(n)}]}
            evidence.write_json(path, data)
            self.assertEqual(evidence.check_split(n, edges, path), [2, 0])
            data["rotations"][0]["1"] = [False]
            evidence.write_json(path, data)
            with self.assertRaisesRegex(ValueError, "invalid rotation"):
                evidence.check_split(n, edges, path)

    def test_unverified_unsat_and_wrong_cnf_cannot_promote_a_verdict(self):
        with tempfile.TemporaryDirectory() as scratch:
            directory = Path(scratch)
            graph = directory / "graph.json"
            cnf = directory / "non9.cnf"
            evidence.write_json(graph, {"num_vertices": 3, "edges": []})
            cnf.write_bytes(b"p cnf 0 0\n")
            self.assertEqual(evidence.replay(directory, None, 1)["verdict"], "UNKNOWN")
            cnf.write_bytes(b"p cnf 0 1\n0\n")
            with self.assertRaisesRegex(ValueError, "does not match"):
                evidence.replay(directory, None, 1)

    def test_density_obstruction_survives_isolated_vertices(self):
        edges = tuple(itertools.combinations(range(11), 2))
        obstruction = evidence.density_obstruction(14, edges)
        self.assertEqual((obstruction["edges"], obstruction["two_layer_limit"]), (55, 54))


if __name__ == "__main__":
    unittest.main()
