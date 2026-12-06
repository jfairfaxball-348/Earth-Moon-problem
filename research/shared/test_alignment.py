import copy
import json
import unittest
from pathlib import Path

from check_alignment import verify
from page_alignment import search


class AlignmentTests(unittest.TestCase):
    def setUp(self):
        self.sulanke = json.loads((Path(__file__).resolve().parents[2] / "validation/sulanke.json").read_text())

    def test_known_nine_chromatic_control(self):
        covered = search(self.sulanke, [], k=9)
        self.assertEqual(verify(self.sulanke, covered)["colourable"], 1)
        lead = search(self.sulanke, [], k=8, conflicts=2000)
        self.assertEqual(verify(self.sulanke, lead)["unresolved"], 1)
        self.assertEqual(lead["leads"][0]["reason"], "solver_unsat_unverified")

    def test_pending_prefixes_partition_and_resume(self):
        triangle = {"n": 3, "E1": [[0, 1]], "E2": [[0, 1], [1, 2]]}
        groups = [[2, 0, 1]]
        partial = search(triangle, groups, k=2, nodes=1)
        self.assertEqual(verify(triangle, partial)["pending"], 6)
        counts = [verify(triangle, search(triangle, groups, prefix=p, k=2)) for p in partial["pending"]]
        self.assertEqual(sum(c["colourable"] for c in counts), 4)
        self.assertEqual(sum(c["unresolved"] for c in counts), 2)
        partial["pending"].pop()
        with self.assertRaises(ValueError):
            verify(triangle, partial)

    def test_bad_palette_and_overlapping_receipt_rejected(self):
        receipt = search(self.sulanke, [])
        bad = copy.deepcopy(receipt)
        bad["palettes"] = [[0] * 11]
        with self.assertRaises(ValueError):
            verify(self.sulanke, bad)
        receipt["pending"].append([])
        with self.assertRaises(ValueError):
            verify(self.sulanke, receipt)

    def test_disjoint_blocks_and_nonplanar_input(self):
        data = {"n": 5, "E1": [[0, 1]], "E2": [[3, 4]]}
        groups = [[1, 0], [2, 4, 3]]
        self.assertEqual(verify(data, search(data, groups))["colourable"], 12)
        with self.assertRaises(ValueError):
            search(data, [[1, 2], [2, 3]])
        with self.assertRaises(AssertionError):
            search(dict(data, E2=[[u, v] for u in range(5) for v in range(u+1, 5)]), [])
