"""The campaign manager: archive rules, resuming, and what happens when a target hit is reported."""
import json
from pathlib import Path
import shutil
import tempfile
from types import SimpleNamespace
import unittest

from tools import earth_moon_campaign as campaign
from tools.earth_moon_discovery import check_triangulation

ARGS = dict(no_seeds=False, max_n=24, min_n=19, job_seconds=5)


def settings(colours, **more):
    return SimpleNamespace(**dict(ARGS, colours=colours, **more))


class Seeds(unittest.TestCase):
    def test_starts_are_triangulation_pairs(self):
        rows = json.loads(campaign.SEEDS.read_text())["seeds"]
        self.assertGreater(len(rows), 5)
        for row in rows:
            for faces in row["faces"]:
                check_triangulation(row["n"], faces)
            self.assertEqual(campaign.fractional_chromatic(row["n"], sorted(campaign.union(row["faces"])))["lower"], 8)


class Archive(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.home = Path(self.folder.name) / "run"

    def tearDown(self):
        self.folder.cleanup()

    def test_repeats_limits_and_resume(self):
        c = campaign.Campaign(self.home, settings(9))
        seeds = [r for rows in c.wander.values() for r in rows]
        self.assertEqual(len(seeds), len(json.loads(campaign.SEEDS.read_text())["seeds"]))
        self.assertFalse(c.offer({k: v for k, v in seeds[0].items() if k != "hash"}))
        for i in range(campaign.CLIMB_KEEP + 5):  # better and better pairs: the worst leave
            self.assertTrue(c.admit({"pool": "climb", "hash": str(i), "n": 20, "band": "8-", "count": 1000 - i}))
        self.assertEqual(len(c.climb[20, "8-"]), campaign.CLIMB_KEEP)
        self.assertFalse(c.admit({"pool": "climb", "hash": "x", "n": 20, "band": "8-", "count": 5000}))
        with c.pool.open("a") as f:
            f.write('{"pool":"climb","ha')  # a line cut short by a crash
        again = campaign.Campaign(self.home, settings(9))
        self.assertEqual(sum(map(len, again.wander.values())), len(seeds))

    def test_a_wrong_target_hit_is_kept_and_stops_the_run(self):
        c = campaign.Campaign(self.home, settings(9))
        row = json.loads(campaign.SEEDS.read_text())["seeds"][0]  # needs nine colours, not ten
        hit = {"kind": "hit", "n": row["n"], "k": 9, "chi_f": 8.0, "faces": row["faces"]}
        self.assertTrue(c.target_hit(hit, "test", "climb", None))
        self.assertTrue((self.home / "UNCERTIFIED.json").exists())
        self.assertFalse((self.home / "BREAKTHROUGH.json").exists())
        with self.assertRaises(SystemExit):
            c.run(1, 1, None)

    @unittest.skipUnless(campaign.EXE.is_file() and (shutil.which("drat-trim") or
                         (campaign.ROOT / "artifacts/tmp/native/bin/drat-trim").is_file()), "needs the engine and drat-trim")
    def test_short_control_run_certifies(self):
        checker = shutil.which("drat-trim") or str(campaign.ROOT / "artifacts/tmp/native/bin/drat-trim")
        c = campaign.Campaign(self.home, SimpleNamespace(**dict(
            ARGS, colours=8, no_seeds=True, min_n=13, max_n=14)))
        c.settings["wall"] = False  # the easy kind is enough to test the path
        c.run(8 / 3600, 2, checker)
        self.assertGreater(c.totals["target hits, certified"], 0)
        self.assertEqual(c.totals["target hits, certified"], c.totals["target hits, distinct"])
        self.assertEqual(c.totals["failed jobs"], 0)
        self.assertEqual(list((self.home / "jobs").iterdir()), [])


if __name__ == "__main__":
    unittest.main()
