import base64
import contextlib
import gzip
import io
import itertools
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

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

    def test_inventory_decodes_base85_packets(self):
        try:
            from tools.earth_moon_inventory import read_records
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "packets.md"
            first, second = (base64.b85encode(gzip.compress(raw)).decode("ascii")
                             for raw in (b'{"n": 10}', b'{"n": 20}\n{"n": 30}\n'))
            self.assertTrue(first.startswith("ABzY8"))
            wrapped = first[:3] + "\n" + first[3:20] + "\n" + first[20:]
            path.write_text(f"```\n{wrapped}\n```\n\n```text\n{first}\n{second}\n```\n", encoding="utf-8")
            self.assertEqual(list(read_records(path)),
                             [("fence 1", {"n": 10}), ("fence 2/packet 1", {"n": 10}),
                              ("fence 2/packet 2", [{"n": 20}, {"n": 30}])])

    def test_inventory_decodes_base85_files(self):
        try:
            from tools.earth_moon_inventory import read_records
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "packet.b85"
            packet = base64.b85encode(gzip.compress(b'{"n": 10}'))
            path.write_bytes(packet[:20] + b"\n" + packet[20:] + b"\n")
            self.assertEqual(list(read_records(path)), [("$", {"n": 10})])

    def test_inventory_filters_targets_that_carry_a_proper_nine_colouring(self):
        try:
            from tools.earth_moon_inventory import extract
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        # Nine colour classes, {0, 1}, {2, 3} and seven single vertices.
        edges = [e for e in itertools.combinations(range(11), 2) if e not in {(0, 1), (2, 3)}]
        ten, nine = [0, 9, *([1] * 2), *range(2, 9)], [0, 0, 1, 1, *range(2, 9)]
        target = {"n": 11, "edges": edges, "word10": ten}
        for extra in ({"word9": nine}, {"words": [ten, nine]}, {"colouring": nine},
                      {"unexpected_name": "".join(map(str, nine))}):
            with self.subTest(extra=extra):
                data, reason = extract(dict(target, **extra), None)
                self.assertEqual(reason, "nine-colouring in graph record")
                self.assertEqual(evidence.check_colouring(11, data["edges"], data["coloring"], 9), 9)

    def test_inventory_keeps_targets_whose_nine_colouring_is_improper(self):
        try:
            from tools.earth_moon_inventory import extract
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        edges = [e for e in itertools.combinations(range(11), 2) if e != (0, 1)]  # needs ten colours
        ten, wrong = [0, 0, *range(1, 10)], [0, 0, 1, 1, *range(2, 9)]
        for extra in ({"word9": wrong}, {"words": [wrong]}, {"word9": wrong[:-1]}):
            with self.subTest(extra=extra):
                data, reason = extract({"n": 11, "edges": edges, "word10": ten, **extra}, None)
                self.assertIsNone(reason)
                self.assertEqual(data["coloring"], ten)

    def test_inventory_treats_an_open_status_as_documented(self):
        try:
            from tools.earth_moon_inventory import extract
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        edges = [e for e in itertools.combinations(range(11), 2) if e != (0, 1)]
        target = {"n": 11, "edges": edges, "word10": [0, 0, *range(1, 10)]}
        for status, reason in (("OPEN", "documented open"), ("geometry unverified", "documented open"),
                               ("OPENED one edge", None), ("CONTROL", None)):
            with self.subTest(status=status):
                self.assertEqual(extract(dict(target, status=status), None)[1], reason)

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


class TestRefresh(unittest.TestCase):
    """Growing a queue from a later intake, with the intake itself replaced by fixed graphs."""

    def setUp(self):
        try:
            from tools import earth_moon_inventory, earth_moon_queue
        except ImportError:
            self.skipTest("requires the offline solver dependencies")
        self.inventory, self.queue = earth_moon_inventory, earth_moon_queue
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.directory = Path(scratch.name) / "queue"

    def item(self, source, n, edges):
        edges = evidence.normalize_edges(edges)
        key = self.inventory.graph_id(n, edges)
        return {"id": key, "data": {"num_vertices": n, "edges": edges}, "score": 0, "documented_open": False,
                "origins": [{"path": source, "record": "$", "labelled_sha256": key}]}

    def call(self, command, *items, excluded=()):
        # The caller may extend these lists, so every intake gets fresh copies.
        found = json.loads(json.dumps(items)), {"snapshot": "0123456789abcdef", "counts": {},
                                                "excluded": list(excluded)}
        with mock.patch.object(self.inventory, "coverage", return_value=found), \
                contextlib.redirect_stdout(io.StringIO()):
            return command(self.directory)

    def test_refresh_appends_only_new_graphs(self):
        path5, cycle5, star5 = ([(i, i + 1) for i in range(4)], [(i, (i + 1) % 5) for i in range(5)],
                                [(0, i) for i in range(1, 5)])
        self.call(self.queue.build, self.item("old-path", 5, path5), self.item("old-cycle", 5, cycle5))
        attempt = self.directory / "attempts" / "0001-5-4" / "001"
        attempt.mkdir(parents=True)
        evidence.write_json(attempt / "result.json", {"verdict": "UNKNOWN"})
        before = evidence.read_json(self.directory / "queue.json")["entries"]
        later = [self.item("old-path", 5, path5), self.item("same-labels", 5, path5),
                 self.item("relabelled", 5, [(2 * i % 5, 2 * (i + 1) % 5) for i in range(5)]),
                 self.item("star", 5, star5), self.item("star-again", 5, [(4, i) for i in range(4)])]
        added = self.call(self.queue.refresh, *later)
        self.assertEqual([entry["id"] for entry in added], ["0003-5-4"])
        saved = evidence.read_json(self.directory / "queue.json")
        self.assertEqual(saved["schema"], 1)
        first, second, third = saved["entries"]
        self.assertEqual([o["path"] for o in first["origins"]], ["old-path", "same-labels"])
        self.assertEqual([o["path"] for o in second["origins"]], ["old-cycle", "relabelled"])
        self.assertEqual([o["path"] for o in third["origins"]], ["star", "star-again"])
        for old, new in zip(before, saved["entries"]):
            self.assertEqual(dict(old, origins=None), dict(new, origins=None))
        self.assertEqual(evidence.digest(self.directory / third["input"]), third["input_sha256"])
        self.assertEqual(saved["refreshes"][0]["added"], ["0003-5-4"])
        states = evidence.read_json(self.directory / "queue-status.json")
        self.assertEqual(states["counts"], {"UNKNOWN": 1, "PENDING": 2})

        self.assertEqual(self.call(self.queue.refresh, *later), [])
        again = evidence.read_json(self.directory / "queue.json")
        self.assertEqual(again["entries"], saved["entries"])
        self.assertEqual(again["refreshes"][1]["added"], [])

    def test_refresh_settles_graphs_the_repository_has_closed(self):
        from types import SimpleNamespace

        k10 = list(itertools.combinations(range(10), 2))
        closed, named = self.item("closed", 10, k10), self.item("named", 10, k10[1:])
        other = self.item("other-labels", 10, k10[:-1])
        self.call(self.queue.build, closed, named)
        verdict = {"reason": "archived literal exclusion", "source": "a replayed proof"}
        rows = [{"id": "0" * 64, "origins": closed["origins"], **verdict},
                {"id": named["id"], "origins": [], "reason": "nonbiplanar in graph record"}]
        # A record's own claim settles nothing; a listed proof settles its graph under any labels.
        self.call(self.queue.refresh, excluded=rows)
        first, second = evidence.read_json(self.directory / "queue.json")["entries"]
        self.assertEqual(first["settled"], verdict)
        self.assertNotIn("settled", second)
        self.call(self.queue.refresh, excluded=[dict(rows[0], origins=other["origins"])])
        self.assertEqual(evidence.read_json(self.directory / "queue.json")["entries"], [first, second])

        if evidence.find_checker(None) is None:
            self.skipTest("requires the local DRAT checker")
        args = SimpleNamespace(drat_trim=None, rounds=True, budgets=[60], workers=1, uncapped=False,
                               seconds=60, proof_seconds=60, limit=None, retry_unknown=False)
        with contextlib.redirect_stdout(io.StringIO()):
            self.queue.run(self.directory, [first], args)
        self.assertFalse((self.directory / "attempts").exists())

    def test_a_ladder_stops_at_the_first_refuted_subgraph(self):
        from types import SimpleNamespace

        if evidence.find_checker(None) is None:
            self.skipTest("requires the local DRAT checker")
        # K10 minus an edge, with a tail, on shuffled labels. The middle step is a K9 inside it. The files
        # are not in size order, and one gives its own label list.
        order = [11, 4, 7, 0, 9, 2, 5, 10, 1, 8]
        full = [(a, b) for a, b in itertools.combinations(order, 2) if {a, b} != {11, 8}] + [(3, 4), (6, 3)]
        source = self.directory.parent / "subgraph-ladder"
        source.mkdir()
        evidence.write_json(source / "a-target.json", {"n": 12, "edges": full})
        evidence.write_json(source / "b-small.json", {"n": 12, "edges": [e for e in full if not {11, 8, 3} & set(e)]})
        evidence.write_json(source / "c-middle.json", {
            "n": 9, "edges": list(itertools.combinations(range(9), 2)), "labels": order[:9]})
        evidence.write_json(source / "notes.json", {"about": "not a graph"})
        self.call(self.queue.build, self.item("other", 5, [(0, 1)]))
        args = SimpleNamespace(drat_trim=None, seconds=60, proof_seconds=60)
        with contextlib.redirect_stdout(io.StringIO()):
            self.queue.ladder(self.directory, source, args)
        record = evidence.read_json(next((self.directory / "ladders").glob("*.json")))
        self.assertEqual([step["graph"] for step in record["steps"]], ["b-small.json", "c-middle.json"])
        self.assertEqual((record["verdict"], record["map"]), ("NOT_BIPLANAR", order[:9]))

        # The next refresh gives the target an entry, if it has none, and passes the refutation on.
        self.assertEqual(len(self.call(self.queue.refresh)), 1)
        entries = evidence.read_json(self.directory / "queue.json")["entries"]
        home = self.directory / "attempts" / entries[1]["id"] / "001"
        self.assertEqual(evidence.replay(home, evidence.find_checker(None), 60)["verdict"], "NOT_BIPLANAR")
        self.assertEqual(self.call(self.queue.refresh), [])
        self.assertEqual(len(list(home.parent.iterdir())), 1)

        evidence.write_json(source / "d-stray.json", {"n": 12, "edges": [(3, 5)]})
        with self.assertRaisesRegex(ValueError, "d-stray.json is not a subgraph"):
            self.queue.read_ladder(source)

    def test_refresh_refuses_while_a_runner_holds_the_queue(self):
        item = self.item("path", 3, [(0, 1), (1, 2)])
        self.call(self.queue.build, item)
        with self.queue.runner_lock(self.directory):
            with self.assertRaisesRegex(ValueError, "already has a runner"):
                self.call(self.queue.refresh, item)


class TestCores(unittest.TestCase):
    """K10 with spare parts attached: its core is K10, which is not biplanar."""

    def setUp(self):
        try:
            import networkx  # noqa: F401
            import pysat  # noqa: F401
        except ImportError:
            self.skipTest("requires the offline solver dependencies")

    @staticmethod
    def padded(order, extra):
        """K10 on the first ten labels of `order`; `extra` edges use positions in `order`."""
        pairs = [*itertools.combinations(range(10), 2), *extra]
        return sorted(tuple(sorted((order[a], order[b]))) for a, b in pairs)

    def queue(self, graphs):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        directory = Path(scratch.name)
        entries = []
        for i, (n, edges) in enumerate(graphs, 1):
            key = f"{i:04d}-{n}-{len(edges)}"
            path = directory / "inputs" / f"{key}.json"
            path.parent.mkdir(exist_ok=True)
            evidence.write_json(path, {"num_vertices": n, "edges": edges})
            entries.append({"id": key, "input": f"inputs/{key}.json", "input_sha256": evidence.digest(path),
                            "vertices": n, "edges": len(edges), "documented_open": False,
                            "has_ten_colouring": False})
            old = directory / "attempts" / key / "001"
            old.mkdir(parents=True)
            evidence.write_json(old / "result.json", {"verdict": "UNKNOWN", "search": "ERROR"})
        return directory, entries

    def pair(self):
        rails = [(0, 10), (1, 10), (10, 11), (2, 11)]
        return [(12, self.padded(list(range(12)), rails)),
                (13, self.padded([12, 3, 7, 0, 9, 1, 11, 5, 2, 8, 4, 6, 10], [*rails, (11, 12)]))]

    def test_isomorphism_is_exact_on_symmetric_blow_ups(self):
        import random
        import networkx as nx
        from tools import earth_moon_cores as cores

        def triple(graph):  # every vertex becomes a triangle; VF2++ stalls on pairs like these
            result = nx.Graph()
            for v in graph:
                result.add_edges_from(itertools.combinations([(v, i) for i in range(3)], 2))
            result.add_edges_from(((a, i), (b, j)) for a, b in graph.edges for i in range(3) for j in range(3))
            return nx.convert_node_labels_to_integers(result)

        petersen, prism = triple(nx.petersen_graph()), triple(nx.circular_ladder_graph(5))
        self.assertIsNone(cores.isomorphism(petersen, prism))
        labels = list(petersen)
        random.Random(3).shuffle(labels)
        copy = nx.relabel_nodes(petersen, dict(zip(petersen, labels)))
        match = cores.isomorphism(petersen, copy)
        self.assertEqual(sorted(match.values()), sorted(copy))
        self.assertTrue(all(copy.has_edge(match[a], match[b]) for a, b in petersen.edges))
        for a, b in itertools.combinations_with_replacement([g for g in nx.graph_atlas_g() if len(g) == 5], 2):
            self.assertEqual(cores.isomorphism(a, b) is not None, nx.is_isomorphic(a, b))

    def test_strip_removes_exactly_the_spare_parts(self):
        from tools import earth_moon_cores as cores

        n, edges = self.pair()[1]
        found = cores.strip(n, edges)
        self.assertEqual(len(found["kept"]), 45)
        self.assertEqual(found["essential"], 45)
        self.assertTrue(found["needs_ten"])
        self.assertEqual(len({v for e in found["kept"] for v in e}), 10)

    def test_reduction_needs_no_solver(self):
        from tools import earth_moon_cores as cores

        k10 = list(itertools.combinations(range(10), 2))
        copycat = [(v, 10) for v in range(9)]  # nine neighbours, all adjacent to vertex 9
        tail = [(v, 11) for v in range(8)] + [(11, 12)]
        kept = cores.reduce(13, sorted(k10 + copycat + tail))
        self.assertEqual(len(kept), 45)  # vertices 9 and 10 are twins; either may go
        self.assertEqual(len({v for e in kept for v in e} - {9, 10}), 9)
        self.assertEqual(cores.reduce(9, list(itertools.combinations(range(9), 2))), [])
        self.assertEqual(cores.reduce(10, k10), k10)

    def test_strip_keeps_to_its_time_limit(self):
        import time
        from tools import earth_moon_cores as cores

        data = frontier.load_candidate("A-65-368")  # has edges the solver cannot settle quickly
        started = time.monotonic()
        found = cores.strip(data["num_vertices"], data["edges"], 8)
        self.assertLess(time.monotonic() - started, 20)
        self.assertLessEqual(found["essential"], len(found["kept"]))

    def test_strip_leaves_a_nine_colourable_graph_alone(self):
        from tools import earth_moon_cores as cores

        edges = list(itertools.combinations(range(9), 2))
        self.assertEqual(cores.strip(9, edges),
                         {"kept": tuple(edges), "essential": 0, "needs_ten": False})

    def test_embedding_must_be_an_injective_subgraph_map(self):
        edges = [(0, 1), (1, 2), (2, 3)]
        evidence.check_embedding(4, edges, 3, [(0, 1), (1, 2)], [3, 2, 1])
        for mapping in ([3, 2, 2], [3, 2], [3, 2, 4], [3, 2, 0], [3, 2, True], None):
            with self.assertRaises(ValueError):
                evidence.check_embedding(4, edges, 3, [(0, 1), (1, 2)], mapping)

    def test_relabelled_copies_share_one_core(self):
        from tools import earth_moon_cores as cores

        directory, entries = self.queue(self.pair())
        store = cores.Cores(directory)
        self.assertEqual(store.prepare(entries, 2), 2)
        self.assertEqual(len(store.cores), 1)
        again = cores.Cores(directory)  # reloaded from disk
        self.assertEqual(again.prepare(entries, 2), 0)
        core = again.shared(entries[1]["id"])
        self.assertIs(core, again.shared(entries[0]["id"]))
        for entry in entries:
            n, edges, _ = evidence.read_graph(directory / entry["input"])
            evidence.check_embedding(n, edges, core["vertices"], core["edges"],
                                     core["members"][entry["id"]]["map"])

    def test_a_graph_that_cannot_be_stripped_is_searched_whole(self):
        from tools import earth_moon_cores as cores

        directory, entries = self.queue(self.pair())
        (directory / entries[0]["input"]).write_text("broken", encoding="utf-8")
        store, said = cores.Cores(directory), []
        self.assertEqual(store.prepare(entries, 2, say=said.append), 1)
        self.assertEqual(len(said), 1)
        self.assertIsNone(store.shared(entries[0]["id"]))
        self.assertIsNotNone(store.shared(entries[1]["id"]))

    def test_a_nine_colourable_core_is_rejected(self):
        from types import SimpleNamespace
        from tools import earth_moon_cores as cores, earth_moon_queue as queue

        checker = evidence.find_checker(None)
        if checker is None:
            self.skipTest("requires the local DRAT checker")
        edges = list(itertools.combinations(range(9), 2))
        directory, entries = self.queue([(9, edges), (9, edges)])
        args = SimpleNamespace(drat_trim=None, rounds=True, budgets=[60], workers=2, uncapped=False,
                               seconds=60, proof_seconds=60, limit=None, retry_unknown=False)
        queue.run(directory, entries, args)
        self.assertEqual(queue.status(directory, entries)[1], {"NINE_COLOURABLE": 2})
        self.assertTrue(cores.Cores(directory).cores[0]["rejected"])

    def test_imported_cuts_hold_in_the_core(self):
        from tools import earth_moon_cores as cores, earth_moon_solver as solver

        n, edges = b43()
        order = list(range(n))
        import random
        random.Random(5).shuffle(order)
        moved = sorted(tuple(sorted((order[a], order[b]))) for a, b in edges)
        neighbors = evidence.adjacency(n, moved)
        import networkx as nx
        rows = solver.edge_contraction_rows(moved, neighbors, solver.clique_scan(nx, n, moved)[1])
        self.assertTrue(rows)
        directory, entries = self.queue([(n, moved)])
        log = directory / "attempts" / entries[0]["id"] / "001" / solver.CUT_LOG
        log.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        lost = edges[0]
        core = {"vertices": n, "edges": edges[1:], "members": {entries[0]["id"]: {"map": order}}}
        target = directory / "imported.jsonl"
        kept = cores.Cores(directory).import_cuts(
            core, lambda m: sorted((directory / "attempts" / m).iterdir()), target)
        resumed = solver.read_cut_log(target, n, tuple(edges[1:]))  # validates every row
        self.assertEqual(len(resumed), kept)
        self.assertGreater(kept, 0)
        self.assertFalse(any(lost in side for row in resumed for side in evidence.obstruction_sides(row)))

    def test_one_search_settles_every_copy_and_replays(self):
        from types import SimpleNamespace
        from tools import earth_moon_queue as queue

        checker = evidence.find_checker(None)
        if checker is None:
            self.skipTest("requires the local DRAT checker")
        directory, entries = self.queue(self.pair())
        args = SimpleNamespace(drat_trim=None, rounds=True, budgets=[60], workers=2, uncapped=False,
                               seconds=60, proof_seconds=60, limit=None, retry_unknown=False)
        queue.run(directory, entries, args)
        rows, counts = queue.status(directory, entries)
        self.assertEqual(counts, {"NOT_BIPLANAR": 2})
        searched = [p for p in (directory / "attempts").glob("*/*") if (p / "progress.json").is_file()]
        self.assertEqual([p.parent.name for p in searched], ["core-0001-10-45"])
        home = directory / "attempts" / entries[1]["id"] / "002"
        self.assertEqual(evidence.replay(home, checker, 60)["verdict"], "NOT_BIPLANAR")
        record = evidence.read_json(home / "core.json")
        used = record["map"][0]
        outside = next(v for v in range(13) if v not in record["map"])
        evidence.write_json(home / "core.json",
                            dict(record, map=[outside if v == used else v for v in record["map"]]))
        with self.assertRaises(ValueError):
            evidence.replay(home, checker, 60)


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
