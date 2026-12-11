import base64
import gzip
import itertools
import json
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


def b43():
    data = frontier.load_candidate("B-43-236")
    return data["num_vertices"], evidence.normalize_edges(data["edges"], data["num_vertices"])


class TestK9Contraction(unittest.TestCase):
    # In B-43-236, Q1 misses only 39 from N(0), and 39-1 is an edge.
    Q1 = [33, 34, 35, 36, 37, 38, 39, 40]

    def record(self, **change):
        row = {"kind": evidence.CONTRACTION, "clique": self.Q1, "branch": [0, 1], "core": [0],
               "first": [[0, 1], [1, 39]], "second": []}
        row.update(change)
        return row

    def test_edge_contraction_record_is_checked_against_the_graph(self):
        n, edges = b43()
        first, second = evidence.check_contraction(n, edges, self.record())
        self.assertEqual((first, second), (((0, 1), (1, 39)), ()))
        bad = {"missing contact": self.record(first=[[0, 1]]),
               "not a clique": self.record(clique=[0, 34, 35, 36, 37, 38, 39, 40], branch=[1, 2],
                                           core=[1], first=[[1, 2]]),
               "branch meets clique": self.record(branch=[0, 1, 39]),
               "core outside branch": self.record(core=[2]),
               "disconnected branch": self.record(branch=[0, 1, 2]),
               "edge outside graph": self.record(first=[[0, 1], [1, 39], [0, 39]]),
               "extra key": dict(self.record(), note="x")}
        for name, row in bad.items():
            with self.subTest(name), self.assertRaises(ValueError):
                evidence.check_contraction(n, edges, row)

    def test_write_json_survives_a_briefly_locked_target(self):
        from unittest import mock

        real = Path.replace
        failures = []

        def flaky(self, target):
            if len(failures) < 2:
                failures.append(target)
                raise PermissionError(5, "Access is denied")
            return real(self, target)

        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "progress.json"
            with mock.patch.object(Path, "replace", flaky):
                evidence.write_json(path, {"phase": "partition_search"})
            self.assertEqual(len(failures), 2)
            self.assertEqual(evidence.read_json(path), {"phase": "partition_search"})

    def test_formula_forbids_both_orientations(self):
        try:
            from pysat import card  # noqa: F401
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        n, edges = b43()
        positions = {e: i for i, e in enumerate(edges, 1)}
        first, second = edges[3:6], edges[7:8]  # the formula encodes any recorded sides
        row = self.record(first=[list(e) for e in first], second=[list(e) for e in second])
        _, clauses = evidence.partition_formula(n, edges, [row])
        a = [positions[e] for e in first]
        b = positions[second[0]]
        self.assertIn([*a, -b], clauses)
        self.assertIn([*(-x for x in a), b], clauses)

    def test_separated_cuts_are_valid_and_violated_by_the_split(self):
        try:
            from tools import earth_moon_solver as solver
            import networkx as nx
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        import random

        n, edges = b43()
        neighbors = evidence.adjacency(n, edges)
        _, cliques = solver.clique_scan(nx, n, edges)
        rng = random.Random(5)
        found = 0
        for _ in range(20):
            parts = ([], [])
            for e in edges:
                parts[rng.getrandbits(1)].append(e)
            layer = [set(p) for p in parts]
            for row in solver.contraction_cuts(n, neighbors, cliques, parts, set(), 50):
                first, second = evidence.check_contraction(n, edges, row)
                self.assertTrue(any(layer[a].issuperset(first) and layer[1 - a].issuperset(second)
                                    for a in (0, 1)))
                found += 1
        self.assertGreater(found, 0)
        for row in solver.edge_contraction_rows(edges, neighbors, cliques):
            evidence.check_contraction(n, edges, row)

    def test_cut_log_drops_a_partly_written_final_line(self):
        try:
            from tools import earth_moon_solver as solver
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        n, edges = b43()
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / solver.CUT_LOG
            line = json.dumps(self.record())
            path.write_text(line + "\n" + line[:20], encoding="utf-8")
            rows = solver.read_cut_log(path, n, edges)
            self.assertEqual(len(rows), 1)
            self.assertEqual(path.read_text(encoding="utf-8"), line + "\n")
            path.write_text(json.dumps(self.record(first=[[0, 1]])) + "\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                solver.read_cut_log(path, n, edges)


class TestSolverRuns(unittest.TestCase):
    def setUp(self):
        try:
            import networkx  # noqa: F401
            import pysat  # noqa: F401
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        self.checker = evidence.find_checker(None)
        if self.checker is None:
            self.skipTest("requires the local DRAT checker")

    def check(self, data, seconds=120):
        from types import SimpleNamespace
        from tools import earth_moon_solver as solver

        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        source = Path(scratch.name) / "graph.json"
        evidence.write_json(source, data)
        directory = Path(scratch.name) / "run"
        directory.mkdir()
        options = SimpleNamespace(seconds=seconds, proof_seconds=120, split_first=True)
        return solver.check_one(source, directory, options, self.checker), directory

    def test_b43_is_refuted_by_replayed_contraction_cuts(self):
        n, edges = b43()
        report, _ = self.check({"num_vertices": n, "edges": edges})
        self.assertEqual(report["verdict"], "NOT_BIPLANAR")
        self.assertEqual(report["proofs"]["nonbiplanar"]["status"], "VERIFIED")
        self.assertGreater(report["obstruction_counts"]["k9_contraction"], 0)

    def test_unlayered_sulanke_graph_gets_a_split_not_a_refutation(self):
        data = evidence.read_json(Path(__file__).resolve().parents[1] / "validation/sulanke.json")
        edges = sorted(map(tuple, data["edges_part1"] + data["edges_part2"]))
        report, _ = self.check({"num_vertices": data["num_vertices"], "edges": edges})
        self.assertEqual(report["verdict"], "NINE_COLOURABLE")
        self.assertIn("layer_edge_counts", report)

    def test_a_satisfiable_colouring_search_exits_cleanly(self):
        # A proof-logging solver that answers SAT used to fail the process at exit.
        import subprocess
        import sys

        root = Path(__file__).resolve().parents[1]
        edges = [(a, b) for a in range(3) for b in range(3, 6)]  # K3,3: core survives peeling
        code = ("import sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); "
                "import earth_moon_solver as s; "
                "print(s.colour(Path(sys.argv[2]), 6, " + repr(edges) + ", 2))")
        with tempfile.TemporaryDirectory() as scratch:
            result = subprocess.run([sys.executable, "-c", code, str(root / "tools"), scratch],
                                    capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(set(json.loads(result.stdout))), 2)

    def test_stop_kills_the_worker(self):
        import threading
        from tools import earth_moon_solver as solver
        from types import SimpleNamespace

        data = frontier.load_candidate("B-56-303")
        stop = threading.Event()
        threading.Timer(3.0, stop.set).start()
        with tempfile.TemporaryDirectory() as scratch:
            directory = Path(scratch)
            evidence.write_json(directory / "graph.json",
                                {"num_vertices": data["num_vertices"], "edges": data["edges"]})
            options = SimpleNamespace(seconds=600, split_first=True)
            self.assertEqual(solver.run_worker(directory, options, stop), "STOPPED")


if __name__ == "__main__":
    unittest.main()
