import itertools
import json
from pathlib import Path
import random
import tempfile
import time
import unittest

from tools import earth_moon_certificate as evidence
try:
    from tools import earth_moon_discovery as discovery
except ModuleNotFoundError as exc:
    if exc.name != "networkx":
        raise
    raise unittest.SkipTest("requires the offline NetworkX dependency") from exc

ROOT = Path(__file__).resolve().parents[1]


def checker():
    try:
        return evidence.find_checker(None) or evidence.find_checker(
            "C:/Earth-Moon-problem/artifacts/tmp/earth-moon-offline/drat-trim.exe")
    except ValueError:
        return None


def pair(n, colours, strategy, seed):
    rng = random.Random(seed)
    config = discovery.strategy_config(strategy, n, colours)
    state = discovery.Pair(n, discovery.random_triangulation(n, rng), discovery.random_triangulation(n, rng),
                           colours, config, (), discovery.Bank(), discovery.independence_terms(config, n))
    return state, rng


def brute_heavy_sets(n, adj, weights, limit):
    count = 0
    for size in range(1, limit + 2):
        for subset in itertools.combinations(range(n), size):
            if sum(weights[v] for v in subset) > limit and all(
                    b not in adj[a] for a, b in itertools.combinations(subset, 2)):
                count += 1
    return count


class TestGeometry(unittest.TestCase):
    def test_random_triangulations_pass_the_independent_check(self):
        rng = random.Random(1)
        for n in (4, 5, 9, 30):
            edges = discovery.check_triangulation(n, discovery.random_triangulation(n, rng))
            self.assertEqual(len(edges), 3 * n - 6)

    def test_the_check_rejects_broken_surfaces(self):
        rng = random.Random(2)
        faces = sorted(discovery.random_triangulation(10, rng))
        with self.assertRaises(ValueError):
            discovery.check_triangulation(10, faces[1:])
        with self.assertRaises(ValueError):  # two disjoint tetrahedra: right counts, wrong surface
            discovery.check_triangulation(8, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
                                              (4, 5, 6), (4, 5, 7), (4, 6, 7), (5, 6, 7)])

    def test_moves_keep_every_incremental_quantity_exact(self):
        for strategy in ("random", "bank", "core", "floor", "hybrid", "weighted", "independence", "seeded", "diversity"):
            state, rng = pair(12, 8, strategy, 3)
            for round_ in range(4):
                colouring, _, _ = discovery.tabu_colour(state.n, state.adj, 8, discovery.dsatur(state.n, state.adj, 8),
                                                        rng, 500)
                state.bank.add(colouring, state.edges(), round_)
                for _ in range(150):
                    roll = rng.random()
                    if roll < 0.08:
                        state.transpose(rng.getrandbits(1), *rng.sample(range(state.n), 2))
                    else:
                        i = rng.getrandbits(1)
                        e = state.layers[i].elist[rng.randrange(len(state.layers[i].elist))]
                        before = state.energy()
                        move, delta = state.predict_flip(i, e)
                        if move is not None:
                            state.flip(i, e, move)
                            self.assertAlmostEqual(state.energy() - before, delta, places=6)
                self.assertTrue(state.check())

    def test_flips_and_transpositions_undo_exactly(self):
        state, rng = pair(15, 9, "hybrid", 4)
        start = (state.zhash, sorted(state.mult.items()), state.energy())
        i, e = 1, state.layers[1].elist[5]
        cd = state.flip(i, e)
        if cd is not None:
            state.flip(i, cd)
        state.transpose(0, 2, 7)
        state.transpose(0, 2, 7)
        self.assertEqual((state.zhash, sorted(state.mult.items()), state.energy()), start)

    def test_the_degree_floor_never_drops_a_vertex_below_k(self):
        state, rng = pair(20, 8, "floor", 11)
        for _ in range(3000):
            i = rng.getrandbits(1)
            e = state.layers[i].elist[rng.randrange(len(state.layers[i].elist))]
            low = {v for v in range(20) if len(state.adj[v]) < 8}
            move, _ = state.predict_flip(i, e)
            if move is not None:
                state.flip(i, e, move)
            self.assertLessEqual({v for v in range(20) if len(state.adj[v]) < 8}, low)
        self.assertTrue(state.check())

    def test_growth_keeps_both_layers_triangulated(self):
        state, rng = pair(8, 8, "bank", 5)
        for _ in range(10):
            state.insert(rng)
        self.assertEqual(state.n, 18)
        self.assertTrue(state.check())
        first, second = state.split()
        self.assertFalse(set(first) & set(second))
        self.assertEqual(sorted(first + second), state.edges())


class TestObjectives(unittest.TestCase):
    def test_removing_an_edge_can_restore_a_defeated_colouring(self):
        state, rng = pair(10, 8, "bank", 6)
        colouring = [v % 8 for v in range(10)]
        state.bank.add(colouring, state.edges(), 0)
        inside = [e for e in state.edges() if colouring[e[0]] == colouring[e[1]]]
        survivors = state.bank.survivors
        self.assertEqual(survivors, int(not inside))
        for e in inside:  # drop every conflicting edge from the union by hand
            state.bank.edge(e, -1)
        self.assertEqual(state.bank.survivors, 1)

    def test_partitions_are_stored_without_colour_names(self):
        bank = discovery.Bank()
        self.assertTrue(bank.add([3, 3, 1, 0], [(0, 2)], 0))
        self.assertFalse(bank.add([5, 5, 2, 7], [(0, 2)], 1))
        self.assertEqual(bank.summary()["size"], 1)

    def test_a_new_vertex_takes_a_free_colour(self):
        bank = discovery.Bank()
        bank.add([0, 1, 2], [(0, 1), (1, 2)], 0)
        bank.add_vertex(3, {0, 1, 2}, 4)
        self.assertEqual(bank.parts[0][3], 3)
        self.assertEqual(bank.c[0], 0)

    def test_independence_counts_match_brute_force(self):
        for strategy in ("weighted", "independence"):
            state, rng = pair(11, 8, strategy, 7)
            for _ in range(200):
                i = rng.getrandbits(1)
                state.flip(i, state.layers[i].elist[rng.randrange(len(state.layers[i].elist))])
            ind = state.indep
            self.assertEqual(ind.count, brute_heavy_sets(state.n, state.adj, ind.weights, ind.limit))

    def test_native_counts_and_colourings_agree_with_python(self):
        if discovery.NATIVE is None:
            self.skipTest("native library not built")
        for n, colours in ((11, 8), (20, 8), (27, 9)):
            state, rng = pair(n, colours, "weighted", 8)
            ind = state.indep
            python = ind.bad((1 << n) - 1, ind.limit + 1, ind.limit + 1)
            self.assertEqual(ind.count, python)
            a, b = next((a, b) for a in range(n) for b in range(a + 1, n) if b not in state.adj[a])
            rows, ind.rows = ind.rows, None
            slow = ind.pair(a, b)
            ind.rows = rows
            self.assertEqual(ind.pair(a, b), slow)
        state, rng = pair(60, 5, "random", 9)
        colouring, conflicts, _ = discovery.tabu_colour(60, state.adj, 5, discovery.dsatur(60, state.adj, 5), rng, 20000)
        self.assertEqual(conflicts, sum(colouring[u] == colouring[v] for u, v in state.edges()))

    def test_the_core_aware_bank_ignores_conflicts_that_peeling_repairs(self):
        state, rng = pair(14, 8, "core", 10)
        colouring, _, _ = discovery.tabu_colour(14, state.adj, 8, discovery.dsatur(14, state.adj, 8), rng, 5000)
        broken = list(colouring)
        u, v = state.edges()[0]
        broken[v] = broken[u]  # one conflict on edge (u, v)
        state.set_core((1 << 14) - 1 & ~(1 << v))  # v outside the core: its conflict does not count
        state.bank.add(broken, [e for e in state.edges() if state.counted(e)], 0)
        self.assertEqual(state.bank.survivors, 1 if all(broken[a] != broken[b] for a, b in state.edges()
                                                       if v not in (a, b)) else 0)
        self.assertTrue(state.check())
        mask = discovery.k_core(14, state.adj, 8)
        for x in range(14):
            if mask >> x & 1:
                self.assertGreaterEqual(sum(mask >> y & 1 for y in state.adj[x]), 8)

    def test_the_weighted_target_at_eleven_vertices_is_sulankes(self):
        self.assertEqual(discovery.independence_limit(11, 8, 2, True), (2, 6))
        self.assertEqual(discovery.independence_limit(40, 9, 3, False), (4, 0))
        self.assertGreaterEqual(discovery.independence_limit(20, 9, 3, True)[0], 3)  # Szeider floor


class TestColouringAndEvidence(unittest.TestCase):
    def test_exact_colouring_and_a_timeout_is_unknown(self):
        k9 = list(itertools.combinations(range(9), 2))
        self.assertEqual(discovery.sat_colour(9, k9, 8, 10)[0], "UNSAT")
        status, colouring = discovery.sat_colour(9, k9, 9, 10)
        self.assertEqual(status, "SAT")
        self.assertEqual(len(set(colouring)), 9)

    def test_sulanke_certifies_as_nine_chromatic_and_a_colourable_graph_does_not(self):
        drat = checker()
        if drat is None:
            self.skipTest("requires the local DRAT checker")
        n, _, layers = evidence.read_graph(ROOT / "validation/sulanke.json")
        with tempfile.TemporaryDirectory() as scratch:
            report = discovery.certify(Path(scratch) / "s", n, layers[0], layers[1], 8, drat, 60, 30)
            self.assertEqual(report["status"], "CERTIFIED")
            self.assertEqual(report["exact_chromatic_number"], 9)
            again = evidence.check_proof(Path(scratch) / "s", "non8",
                                         evidence.colour_formula(*evidence.read_graph(
                                             Path(scratch) / "s/graph.json")[:2], 8)[:2], drat, 60)
            self.assertEqual(again["status"], "VERIFIED")
            report = discovery.certify(Path(scratch) / "t", n, layers[0], layers[1], 9, drat, 60, 30)
            self.assertEqual(report["status"], "COLOURABLE")

    def test_overlapping_or_nonplanar_layers_are_refused(self):
        drat = checker()
        if drat is None:
            self.skipTest("requires the local DRAT checker")
        k5 = list(itertools.combinations(range(5), 2))
        with tempfile.TemporaryDirectory() as scratch:
            with self.assertRaises(ValueError):
                discovery.certify(Path(scratch) / "a", 5, k5, [], 3, drat, 10)
            with self.assertRaises(ValueError):
                discovery.certify(Path(scratch) / "b", 5, k5[:5], k5[4:], 3, drat, 10)


class TestCampaigns(unittest.TestCase):
    def settings(self, **extra):
        return {"colours": 8, "workers": 1, "lineages": 1, "orders": [11], "strategies": ["bank"],
                "lineage_seconds": 30.0, "slice_seconds": 30.0, "drat_trim": str(checker()), **extra}

    def test_checkpoints_resume_exactly(self):
        with tempfile.TemporaryDirectory() as scratch:
            campaign = discovery.create_campaign(scratch, self.settings(colours=9, orders=[16]))
            spec = campaign["specs"][0]
            first = discovery.Lineage(Path(scratch) / "x", spec, campaign)
            for _ in range(300):
                first.step(0.5)
            first.checkpoint()
            second = discovery.Lineage(Path(scratch) / "x", spec, campaign)
            for _ in range(300):
                first.step(0.5)
                second.step(0.5)
            self.assertEqual(first.state.zhash, second.state.zhash)
            self.assertEqual(first.state.bank.state(), second.state.bank.state())

    def test_a_strategy_switch_keeps_the_degree_floor(self):
        with tempfile.TemporaryDirectory() as scratch:
            campaign = discovery.create_campaign(scratch, self.settings(colours=9, orders=[20], strategies=["floor"],
                                                                        on_stagnation=["switch"]))
            spec = campaign["specs"][0]
            lineage = discovery.Lineage(Path(scratch) / "x", spec, campaign)
            for _ in range(5):
                lineage.stagnate()
                self.assertTrue(lineage.config["floor"] and lineage.config["core"] and lineage.state.floor)
                self.assertGreaterEqual(lineage.state.weights["deficit"], 1.0)
            self.assertNotEqual(lineage.config["name"], "floor")
            lineage.checkpoint()
            again = discovery.Lineage(Path(scratch) / "x", spec, campaign)
            self.assertTrue(again.state.floor and again.config["core"])
            bank = discovery.create_campaign(Path(scratch) / "b", self.settings(colours=9, on_stagnation=["switch"]))
            plain = discovery.Lineage(Path(scratch) / "y", bank["specs"][0], bank)
            plain.stagnate()
            self.assertFalse(plain.state.floor)  # lineages that began without the floor are unchanged

    def test_stop_file_ends_a_lineage_and_a_positive_control_certifies(self):
        if checker() is None:
            self.skipTest("requires the local DRAT checker")
        with tempfile.TemporaryDirectory() as scratch:
            campaign = discovery.create_campaign(scratch, self.settings(bench=True))
            spec = campaign["specs"][0]
            (Path(scratch) / discovery.STOP_FILE).write_text("stop")
            lineage = discovery.Lineage(Path(scratch) / "lineages" / spec["id"], spec, campaign)
            self.assertEqual(lineage.run(time.time() + 30, discovery.stop_paths(scratch), True), "STOPPED")
            (Path(scratch) / discovery.STOP_FILE).unlink()
            self.assertEqual(lineage.run(time.time() + 60, discovery.stop_paths(scratch), True), "CERTIFIED")
            progress = json.loads((Path(scratch) / "lineages" / spec["id"] / "progress.json").read_text())
            self.assertEqual(progress["highest_certified_lower_bound"], 9)
            self.assertFalse((Path(scratch) / discovery.BREAKTHROUGH).exists())  # a control is no breakthrough


if __name__ == "__main__":
    unittest.main()
