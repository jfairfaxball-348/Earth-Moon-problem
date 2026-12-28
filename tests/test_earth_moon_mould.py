"""The moulding engine's exact counts against brute force, and its hits against full certification."""
import json
from pathlib import Path
import random
import shutil
import subprocess
import tempfile
import unittest

from tools.earth_moon_mould import edges_of, orient
from tools.earth_moon_discovery import check_triangulation, random_triangulation

SOURCE = Path(__file__).resolve().parents[1] / "tools/native/earth_moon_mould.cpp"


def brute(n, edges, k):
    """Every partition into at most k independent sets, by placing vertices one at a time."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    total, same, classes = 0, {}, []

    def place(v):
        nonlocal total
        if v == n:
            total += 1
            for c in classes:
                for i, a in enumerate(c):
                    for b in c[i + 1:]:
                        same[a, b] = same.get((a, b), 0) + 1
            return
        for c in classes:
            if not adj[v].intersection(c):
                c.append(v)
                place(v + 1)
                c.pop()
        if len(classes) < k:
            classes.append([v])
            place(v + 1)
            classes.pop()

    place(0)
    return total, same


@unittest.skipUnless(shutil.which("g++"), "needs g++")
class Mould(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.TemporaryDirectory()
        cls.exe = str(Path(cls.folder.name) / "mould")
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", cls.exe, str(SOURCE)], check=True)

    @classmethod
    def tearDownClass(cls):
        cls.folder.cleanup()

    def test_counts_match_brute_force(self):
        rng, path = random.Random(7), Path(self.folder.name) / "g.txt"
        for _ in range(60):
            n, k = rng.randint(5, 10), rng.randint(2, 7)
            p = rng.uniform(0.2, 0.9)
            edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < p]
            path.write_text(f"{n} {len(edges)}\n" + "\n".join(f"{u} {v}" for u, v in edges))
            rows = subprocess.run([self.exe, "count", str(k), str(path)], check=True, capture_output=True, text=True).stdout.split("\n")
            total, same = brute(n, edges, k)
            self.assertEqual(int(rows[0]), total)
            found = {tuple(map(int, r.split()[:2])): int(r.split()[2]) for r in rows[1:] if r}
            self.assertEqual(found, same)

    def test_hits_are_two_triangulations_needing_nine(self):
        out = subprocess.run([self.exe, "run", "n=13", "k=8", "seconds=20", "temp=0.3", "hits=2"], check=True, capture_output=True, text=True).stdout
        hits = [r for r in map(json.loads, out.splitlines()) if r["kind"] == "hit"]
        self.assertEqual(len(hits), 2)
        for row in hits:
            for faces in row["faces"]:
                check_triangulation(13, faces)
            total, _ = brute(13, edges_of(row["faces"][0]) | edges_of(row["faces"][1]), 8)
            self.assertEqual(total, 0)

    def test_orient(self):
        faces = orient(random_triangulation(12, random.Random(3)))
        directed = [(f[i], f[(i + 1) % 3]) for f in faces for i in range(3)]
        self.assertEqual(len(directed), len(set(directed)))


if __name__ == "__main__":
    unittest.main()
