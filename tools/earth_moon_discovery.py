#!/usr/bin/env python3
"""Geometry-first discovery engine for Earth–Moon lower bounds ("Operation Sulanke").

Every candidate is the edge union of two labelled sphere triangulations T0, T1 on the same
vertices, so it is biplanar by construction: E(T0) and E(T1) - E(T0) are planar. Moves keep both
triangulations valid. The search then pushes the union towards needing more than K colours
(K = 9 for the real target, K = 8 for the positive control that rediscovers nine-chromatic
graphs).

The main objective is a bank of K-colour partitions found by the colouring checks. Each stored
partition counts the union edges inside its classes; a partition with no such edge is a proper
colouring that still survives. Moves are scored by how many surviving partitions they destroy
and how close defeated ones come to returning. When none survives, a fresh colouring check runs:
fast tabu search, then an exact SAT query. Destroying every stored partition proves nothing; only
an UNSAT answer, replayed by drat-trim, counts, and then only after the split is rechecked.

Nothing here is evidence until `certify` has written and checked it with the solver's own
evidence code (`earth_moon_certificate`). Heuristic scores are kept apart from certificates.

    python tools/earth_moon_discovery.py run DIR [--workers 2] [--hours 1] ...
    python tools/earth_moon_discovery.py status DIR
    python tools/earth_moon_discovery.py stop DIR
    python tools/earth_moon_discovery.py resume DIR
    python tools/earth_moon_discovery.py harvest DIR
    python tools/earth_moon_discovery.py bench DIR --colours 8 ...

See tools/EARTH_MOON_DISCOVERY.md.
"""

import argparse
import ctypes
from collections import Counter, OrderedDict
import gzip
import itertools
import json
import math
import os
from pathlib import Path
import random
import subprocess
import sys
import threading
import time

if __package__:
    from . import earth_moon_certificate as evidence
    from .s025_cover_anneal import Layer, stacked
else:
    import earth_moon_certificate as evidence
    from s025_cover_anneal import Layer, stacked

ROOT = Path(__file__).resolve().parents[1]
ENGINE = "discovery-v1"
STOP_FILE = "STOP"
BREAKTHROUGH = "BREAKTHROUGH.json"
MASK64 = (1 << 64) - 1


# --------------------------------------------------------------------------- small utilities

def now():
    return time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime())


def atomic_json(path, data):
    """Write JSON so a reader never sees a partial file (retry: Windows scanners hold files)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    for delay in (0.05, 0.1, 0.2, 0.5, 1.0, None):
        try:
            os.replace(temporary, path)
            return
        except PermissionError:
            if delay is None:
                raise
            time.sleep(delay)


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def edge(u, v):
    return (u, v) if u < v else (v, u)


def zkey(e):
    """A fixed 64-bit key per vertex pair, for incremental (Zobrist) hashing of the union."""
    x = (e[0] * 0x9E3779B97F4A7C15 + e[1] * 0xC2B2AE3D27D4EB4F + 0x165667B19E3779F9) & MASK64
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & MASK64
    return x ^ (x >> 31)


def private_bytes():
    """This process's private memory on Windows (0 elsewhere): no psutil on this laptop."""
    if os.name != "nt":
        return 0

    class Counters(ctypes.Structure):
        _fields_ = [("cb", ctypes.c_ulong), ("PageFaultCount", ctypes.c_ulong),
                    ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                    ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaNonPagedPoolUsage", ctypes.c_size_t), ("PagefileUsage", ctypes.c_size_t),
                    ("PeakPagefileUsage", ctypes.c_size_t), ("PrivateUsage", ctypes.c_size_t)]

    counters = Counters()
    counters.cb = ctypes.sizeof(Counters)
    try:
        handle = ctypes.windll.kernel32.GetCurrentProcess()
        ctypes.windll.psapi.GetProcessMemoryInfo(handle, ctypes.byref(counters), counters.cb)
        return counters.PrivateUsage
    except (AttributeError, OSError):
        return 0


def _native():
    """The optional C++ hot loops (tools/native/earth_moon_discovery.cpp); None means pure Python."""
    if os.environ.get("EARTH_MOON_DISCOVERY_NATIVE", "1") == "0":
        return None
    for name in ("earth_moon_discovery.dll", "earth_moon_discovery.so"):
        path = Path(__file__).resolve().parent / "native" / name
        if not path.is_file():
            continue
        try:
            lib = ctypes.CDLL(str(path))
            u64, i32 = ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int32)
            lib.heavy_count.argtypes = [ctypes.c_int, ctypes.c_int, u64, i32, ctypes.c_int]
            lib.heavy_count.restype = ctypes.c_longlong
            lib.heavy_pair.argtypes = [ctypes.c_int, ctypes.c_int, u64, i32, ctypes.c_int, ctypes.c_int, ctypes.c_int]
            lib.heavy_pair.restype = ctypes.c_longlong
            lib.dsatur.argtypes = [ctypes.c_int, i32, i32, ctypes.c_int, i32]
            lib.dsatur.restype = None
            lib.tabu_colour.argtypes = [ctypes.c_int, i32, i32, ctypes.c_int, i32, ctypes.c_longlong,
                                        ctypes.c_ulonglong, ctypes.POINTER(ctypes.c_longlong)]
            lib.tabu_colour.restype = ctypes.c_int
            return lib
        except (OSError, AttributeError):
            pass
    return None


NATIVE = _native()


# --------------------------------------------------------------------------- triangulations

def random_triangulation(n, rng):
    """A random stacked sphere triangulation on range(n) with shuffled labels, then mixed by flips."""
    perm = list(range(n))
    rng.shuffle(perm)
    layer = make_layer({tuple(sorted(perm[v] for v in f)) for f in stacked(n, rng)})
    for _ in range(20 * n):
        e = layer.elist[rng.randrange(len(layer.elist))]
        move = layer.flip(e)
        if move is not None:
            layer.apply(e, *move)
    return layer.faces


def complete_layer(n, edges, rng):
    """Faces of a sphere triangulation on range(n) containing the planar edge set `edges`."""
    if __package__:
        from .earth_moon_anneal import triangulate
    else:
        from earth_moon_anneal import triangulate
    return triangulate(n, list(edges), set(), rng)


def check_triangulation(n, faces):
    """Raise unless `faces` is a simplicial sphere triangulation on exactly range(n), n >= 4.

    Independent of the search code: every face a triple of distinct vertices, each edge in exactly
    two faces, each vertex link a single cycle (a closed surface), and Euler characteristic two.
    """
    faces = [tuple(sorted(f)) for f in faces]
    if n < 4 or len(set(faces)) != len(faces) or len(faces) != 2 * n - 4:
        raise ValueError("wrong number of faces for a sphere triangulation")
    count = Counter()
    links = [[] for _ in range(n)]
    for a, b, c in faces:
        if not (0 <= a < b < c < n):
            raise ValueError("face is not a triple of distinct vertices in range")
        for x, y in ((a, b), (a, c), (b, c)):
            count[x, y] += 1
        links[a].append((b, c))
        links[b].append((a, c))
        links[c].append((a, b))
    if any(k != 2 for k in count.values()) or len(count) != 3 * n - 6:
        raise ValueError("an edge is not in exactly two faces")
    for v, link in enumerate(links):
        if len(link) < 3:
            raise ValueError(f"vertex {v} has degree below three")
        around = {}
        for x, y in link:
            around.setdefault(x, []).append(y)
            around.setdefault(y, []).append(x)
        if any(len(ns) != 2 for ns in around.values()):
            raise ValueError(f"the link of vertex {v} is not a cycle")
        start, previous, current, steps = link[0][0], None, link[0][0], 0
        while True:
            nxt = around[current][0] if around[current][0] != previous else around[current][1]
            previous, current, steps = current, nxt, steps + 1
            if current == start:
                break
        if steps != len(around):
            raise ValueError(f"the link of vertex {v} is not one cycle")
    if n - len(count) + len(faces) != 2:
        raise ValueError("Euler characteristic is not two")
    return {e for e in count}


def make_layer(faces, elist=None):
    """A Layer whose random-edge order is fixed (sorted, or as saved), so resumed runs repeat exactly."""
    layer = Layer(faces)
    layer.elist = [tuple(e) for e in elist] if elist is not None else sorted(layer.ef)
    if set(layer.elist) != set(layer.ef) or len(layer.elist) != len(layer.ef):
        raise ValueError("saved edge order does not match the faces")
    layer.pos = {e: k for k, e in enumerate(layer.elist)}
    return layer


def layer_insert(layer, face, w):
    """Stack vertex w into a face: the layer stays a sphere triangulation."""
    a, b, c = face
    layer.faces.remove(face)
    for x in ((a, b), (a, c), (b, c)):
        layer.ef[x].remove(face)
    for f in ((a, b, w), (a, c, w), (b, c, w)):
        f = tuple(sorted(f))
        layer.faces.add(f)
        for x in itertools.combinations(f, 2):
            if x not in layer.ef:
                layer.ef[x] = []
                layer.pos[x] = len(layer.elist)
                layer.elist.append(x)
            layer.ef[x].append(f)


# --------------------------------------------------------------------------- colouring bank

class Bank:
    """Distinct K-colour partitions with weights, and their conflict counts on the current union.

    A partition is stored by class (colour names do not matter). `c[i]` is the number of union
    edges inside a class of partition i, updated per union edge through a cached bitmask of the
    partitions in which the edge's ends share a class. Energy is sum w_i * max(0, tau - c_i):
    a surviving colouring costs tau * w_i and each conflict, up to tau, earns w_i back.

    Bitmasks of the partitions with c < tau and c <= tau make a flip's energy change a few
    bit operations: only partitions that are nearly alive can change the energy.
    """

    def __init__(self, tau=2, cap=192):
        self.tau, self.cap = tau, cap
        self.parts, self.w, self.c, self.born = [], [], [], []
        self.keys = {}
        self.cache = {}
        self.live = self.lt = self.le = self.zero = 0
        self.energy = 0.0
        self.added = 0

    @property
    def survivors(self):
        return self.zero.bit_count()

    def h(self, c):
        return self.tau - c if c < self.tau else 0

    def mask(self, e):
        m = self.cache.get(e)
        if m is None:
            u, v = e
            m = 0
            for i, part in enumerate(self.parts):
                if part is not None and part[u] == part[v]:
                    m |= 1 << i
            self.cache[e] = m
        return m

    def _flags(self, i):
        bit, c, tau = 1 << i, self.c[i], self.tau
        self.lt = self.lt | bit if c < tau else self.lt & ~bit
        self.le = self.le | bit if c <= tau else self.le & ~bit
        self.zero = self.zero | bit if c == 0 else self.zero & ~bit

    def _shift(self, i, d):
        old = self.c[i]
        new = old + d
        self.c[i] = new
        tau = self.tau
        if old <= tau or new <= tau:
            self.energy += self.w[i] * ((tau - new if new < tau else 0) - (tau - old if old < tau else 0))
            self._flags(i)

    def edge(self, e, d):
        m = self.mask(e) & self.live
        while m:
            low = m & -m
            self._shift(low.bit_length() - 1, d)
            m ^= low

    def weight(self, m):
        total = 0.0
        w = self.w
        while m:
            low = m & -m
            total += w[low.bit_length() - 1]
            m ^= low
        return total

    def predict(self, adds, removes):
        """Energy change if these union edges appear and disappear (no state change)."""
        if len(adds) <= 1 and len(removes) <= 1:
            a = self.mask(adds[0]) & self.live if adds else 0
            r = self.mask(removes[0]) & self.live if removes else 0
            return self.weight(r & ~a & self.le) - self.weight(a & ~r & self.lt)
        delta = {}
        for e, d in itertools.chain(((e, 1) for e in adds), ((e, -1) for e in removes)):
            m = self.mask(e) & self.live
            while m:
                low = m & -m
                i = low.bit_length() - 1
                delta[i] = delta.get(i, 0) + d
                m ^= low
        return sum(self.w[i] * (self.h(self.c[i] + d) - self.h(self.c[i])) for i, d in delta.items() if d)

    @staticmethod
    def canonical(colouring):
        names = {}
        return tuple(names.setdefault(c, len(names)) for c in colouring)

    def add(self, colouring, edges, born):
        """Store a partition (bumping its weight if known). Returns True if it was new."""
        key = self.canonical(colouring)
        if key in self.keys:
            i = self.keys[key]
            old = self.w[i]
            self.w[i] = max(old, 1.0) * 1.5
            self.energy += (self.w[i] - old) * self.h(self.c[i])
            return False
        part = list(key)
        i = len(self.parts)
        bit = 1 << i
        self.parts.append(part)
        self.w.append(1.0)
        self.c.append(sum(part[u] == part[v] for u, v in edges))
        self.born.append(born)
        self.keys[key] = i
        self.live |= bit
        self._flags(i)
        self.energy += self.h(self.c[i])
        for (u, v), m in self.cache.items():
            if part[u] == part[v]:
                self.cache[u, v] = m | bit
        self.added += 1
        if self.live.bit_count() > self.cap:
            self.evict()
        if len(self.parts) > 3 * self.cap:
            self.compact()
        return True

    def evict(self):
        """Drop the partition that matters least: well defeated, light and old."""
        live = [i for i, p in enumerate(self.parts) if p is not None]
        self.remove(min(live, key=lambda j: (self.c[j] < self.tau, self.w[j], self.born[j])))

    def remove(self, i):
        self.energy -= self.w[i] * self.h(self.c[i])
        del self.keys[tuple(self.parts[i])]
        self.parts[i] = None
        self.w[i] = 0.0
        clear = ~(1 << i)
        self.live &= clear
        self.lt &= clear
        self.le &= clear
        self.zero &= clear

    def compact(self):
        """Renumber live partitions densely; cached masks are rebuilt on demand."""
        live = [i for i, p in enumerate(self.parts) if p is not None]
        self.parts = [self.parts[i] for i in live]
        self.w = [self.w[i] for i in live]
        self.c = [self.c[i] for i in live]
        self.born = [self.born[i] for i in live]
        self.keys = {tuple(p): i for i, p in enumerate(self.parts)}
        self.cache = {}
        self.live = (1 << len(self.parts)) - 1
        self.lt = self.le = self.zero = 0
        for i in range(len(self.parts)):
            self._flags(i)

    def recount(self, edges):
        """Recompute every conflict count, flag and the energy for a new union."""
        self.compact()
        for i, part in enumerate(self.parts):
            self.c[i] = sum(part[u] == part[v] for u, v in edges)
        self.lt = self.le = self.zero = 0
        for i in range(len(self.parts)):
            self._flags(i)
        self.energy = sum(self.w[i] * self.h(self.c[i]) for i in range(len(self.parts)))

    def decay(self, factor):
        for i, part in enumerate(self.parts):
            if part is not None:
                self.w[i] *= factor
        self.energy = sum(self.w[i] * self.h(self.c[i]) for i, p in enumerate(self.parts) if p is not None)

    def add_vertex(self, w, neighbours, k):
        """Extend every partition to new vertex w: a free class if one exists, else the least used.

        Cached masks stay valid: they cover pairs of old vertices, whose classes do not change.
        """
        for i, part in enumerate(self.parts):
            if part is None:
                continue
            used = Counter(part[u] for u in neighbours)
            classes = set(part)
            free = sorted(c for c in classes if c not in used)
            if not free and len(classes) < k:
                free = [len(classes)]  # an unused colour; appending it keeps the canonical form
            colour = free[0] if free else min(classes, key=lambda c: (used[c], c))
            part.append(colour)
            if used[colour]:
                self._shift(i, used[colour])
        self.keys = {tuple(p): i for i, p in enumerate(self.parts) if p is not None}  # still distinct

    def best(self, count=1):
        live = [i for i, p in enumerate(self.parts) if p is not None]
        live.sort(key=lambda i: (self.c[i], -self.w[i]))
        return [self.parts[i] for i in live[:count]]

    def state(self):
        live = [i for i, p in enumerate(self.parts) if p is not None]
        return {"tau": self.tau, "cap": self.cap, "parts": [self.parts[i] for i in live],
                "w": [round(self.w[i], 6) for i in live], "born": [self.born[i] for i in live],
                "added": self.added}

    @classmethod
    def load(cls, data, edges):
        bank = cls(data["tau"], data["cap"])
        for part, weight, born in zip(data["parts"], data["w"], data["born"]):
            bank.add(part, edges, born)
            i = bank.keys[bank.canonical(part)]
            bank.energy += (weight - bank.w[i]) * bank.h(bank.c[i])
            bank.w[i] = weight
        bank.added = data["added"]
        return bank

    def verify(self, edges):
        """Recompute counts, flags and energy from scratch; raise on any mismatch."""
        energy, live, zero = 0.0, 0, 0
        for i, part in enumerate(self.parts):
            if part is None:
                continue
            c = sum(part[u] == part[v] for u, v in edges)
            if c != self.c[i]:
                raise AssertionError("colouring-bank conflict count out of step")
            live |= 1 << i
            zero |= (c == 0) << i
            energy += self.w[i] * self.h(c)
            if bool(self.lt >> i & 1) != (c < self.tau) or bool(self.le >> i & 1) != (c <= self.tau):
                raise AssertionError("colouring-bank threshold masks out of step")
        for (u, v), m in self.cache.items():
            want = sum(1 << i for i, p in enumerate(self.parts) if p is not None and p[u] == p[v])
            if m & live != want:
                raise AssertionError("colouring-bank pair mask out of step")
        if live != self.live or zero != self.zero or abs(energy - self.energy) > 1e-6 * max(1.0, energy):
            raise AssertionError("colouring-bank totals out of step")

    def summary(self):
        live = [i for i, p in enumerate(self.parts) if p is not None]
        return {"size": len(live), "survivors": self.survivors, "energy": round(self.energy, 3),
                "added": self.added,
                "defeated_by_one_edge": sum(self.c[i] == 1 for i in live),
                "class_size_profiles": len({tuple(sorted(Counter(self.parts[i]).values())) for i in live})}


# --------------------------------------------------------------------------- independence objective

class Independence:
    """Count independent sets of weight > `limit`, of at most limit + 1 vertices (S025 arm A).

    Zero means every independent set weighs at most `limit`, so any colouring needs at least
    total weight / limit colours: with total > K * limit that is a SAT-free proof of chi > K.
    """

    def __init__(self, n, adjm, weights, limit):
        self.n, self.weights, self.limit = n, list(weights), limit
        self.adjm = adjm
        self.rows = None
        if NATIVE is not None:
            self.words = (n + 63) // 64
            self.rows = (ctypes.c_uint64 * (n * self.words))()
            self.cweights = (ctypes.c_int32 * n)(*self.weights)
            for v in range(n):
                self.row(v)
        self.count = self.count_all()

    def row(self, v):
        """Copy vertex v's adjacency into the native bitset rows."""
        if self.rows is not None:
            bits, words = self.adjm[v], self.words
            for x in range(words):
                self.rows[v * words + x] = (bits >> (64 * x)) & MASK64

    def nonadj(self, v):
        return ((1 << self.n) - 1) & ~self.adjm[v] & ~(1 << v)

    def bad(self, mask, need, left):
        """Independent sets T within mask, |T| <= left, weight(T) >= need (each set once)."""
        total = 1 if need <= 0 else 0
        if left == 0:
            return total
        while mask:
            v = (mask & -mask).bit_length() - 1
            mask &= mask - 1
            total += self.bad(mask & self.nonadj(v), need - self.weights[v], left - 1)
        return total

    def count_all(self):
        if self.rows is not None:
            return NATIVE.heavy_count(self.n, self.words, self.rows, self.cweights, self.limit)
        return self.bad((1 << self.n) - 1, self.limit + 1, self.limit + 1)

    def pair(self, a, b):
        """Bad sets containing a and b (a, b nonadjacent in the current union)."""
        if self.rows is not None:
            return NATIVE.heavy_pair(self.n, self.words, self.rows, self.cweights, self.limit, a, b)
        mask = self.nonadj(a) & self.nonadj(b) & ~(1 << a) & ~(1 << b)
        return self.bad(mask, self.limit + 1 - self.weights[a] - self.weights[b], self.limit - 1)

    def total_weight(self):
        return sum(self.weights)


def independence_limit(n, colours, alpha_floor, weighted):
    """Weight limit A and anchor count K with total weight n + K > colours * A.

    Unweighted: A = ceil(n / colours) - 1, so alpha <= A gives chi > colours. Weighted (S025 arm A):
    A = ceil(n / colours) and K = colours * A + 1 - n anchors of weight two, which for n = 11 and
    eight colours forces exactly the K6 v C5 pattern. A never drops below alpha_floor (Szeider:
    biplanar graphs with independence number at most two are nine-colourable).
    """
    if not weighted and math.ceil(n / colours) - 1 >= alpha_floor:
        return math.ceil(n / colours) - 1, 0
    limit = max(alpha_floor, math.ceil(n / colours))
    anchors = colours * limit + 1 - n
    if anchors > n:
        raise ValueError("no weighted independence target at this order")
    return limit, max(0, anchors)


# --------------------------------------------------------------------------- the search state

class Pair:
    """Two sphere triangulations, their union with multiplicities, and the objective terms."""

    def __init__(self, n, faces0, faces1, colours, strategy, protected=(), bank=None,
                 independence=None, orders=(None, None)):
        self.n = n
        self.colours = colours
        self.layers = [make_layer(faces0, orders[0]), make_layer(faces1, orders[1])]
        self.mult = {}
        self.adj = [set() for _ in range(n)]
        self.adjm = [0] * n
        self.zhash = 0
        self.bank = bank or Bank()
        self.protected = set(map(tuple, protected))
        self.missing = 0
        self.indep = None
        self.weights = strategy.get("weights", {})
        self.core = (1 << n) - 1  # the bank counts only conflicts with both ends in here
        # Degree target: colours plus slack, so that the colours-core does not fall apart when one
        # vertex drops below it. deficit = sum over vertices of max(0, target - degree).
        self.target = colours + strategy.get("slack", 2)
        self.deficit = 0
        self.low = 0  # vertices of degree below colours
        self.floor = strategy.get("floor", False)  # never take a vertex from degree >= K to below K
        for layer in self.layers:
            for e in layer.ef:
                self.mult[e] = self.mult.get(e, 0) + 1
        for e in self.mult:
            self._link(e, True)
        self.deficit = sum(max(0, self.target - len(a)) for a in self.adj)
        self.low = sum(len(a) < colours for a in self.adj)
        self.missing = sum(e not in self.mult for e in self.protected)
        self.bank.recount(list(self.mult))
        if independence is not None:
            weights, limit = independence
            self.indep = Independence(n, self.adjm, weights, limit)

    # union bookkeeping -----------------------------------------------------
    def _link(self, e, present):
        u, v = e
        k, c = self.target, self.colours
        if present:
            self.deficit -= (len(self.adj[u]) < k) + (len(self.adj[v]) < k)
            self.low -= (len(self.adj[u]) == c - 1) + (len(self.adj[v]) == c - 1)
            self.adj[u].add(v)
            self.adj[v].add(u)
            self.adjm[u] |= 1 << v
            self.adjm[v] |= 1 << u
        else:
            self.adj[u].discard(v)
            self.adj[v].discard(u)
            self.adjm[u] &= ~(1 << v)
            self.adjm[v] &= ~(1 << u)
            self.deficit += (len(self.adj[u]) < k) + (len(self.adj[v]) < k)
            self.low += (len(self.adj[u]) == c - 1) + (len(self.adj[v]) == c - 1)
        self.zhash ^= zkey(e)
        if self.indep is not None:
            self.indep.row(u)
            self.indep.row(v)

    def counted(self, e):
        return self.core >> e[0] & self.core >> e[1] & 1

    def set_core(self, mask):
        """Count bank conflicts only inside `mask` (a K-core): colourings of it always extend.

        Only edges that enter or leave the counted set change the bank, one edge at a time.
        """
        old, self.core = self.core, mask
        changed = old ^ mask
        for e in self.mult:
            u, v = e
            if (changed >> u | changed >> v) & 1:
                was, now = old >> u & old >> v & 1, mask >> u & mask >> v & 1
                if was != now:
                    self.bank.edge(e, 1 if now else -1)

    def _inc(self, e):
        m = self.mult.get(e, 0)
        self.mult[e] = m + 1
        if m == 0:
            if self.indep is not None:
                self.indep.count -= self.indep.pair(*e)
            self._link(e, True)
            if self.counted(e):
                self.bank.edge(e, 1)
            if e in self.protected:
                self.missing -= 1

    def _dec(self, e):
        m = self.mult[e]
        if m == 1:
            del self.mult[e]
            self._link(e, False)
            if self.indep is not None:
                self.indep.count += self.indep.pair(*e)
            if self.counted(e):
                self.bank.edge(e, -1)
            if e in self.protected:
                self.missing += 1
        else:
            self.mult[e] = m - 1

    # objective ---------------------------------------------------------------
    def energy(self):
        w = self.weights
        total = (w.get("bank", 0.0) * self.bank.energy + w.get("protect", 0.0) * self.missing
                 + w.get("deficit", 0.0) * self.deficit)
        if self.indep is not None:
            total += w.get("independence", 0.0) * self.indep.count
        return total

    def predict_flip(self, i, e):
        """(move, energy change) for flipping e in layer i, without changing anything."""
        move = self.layers[i].flip(e)
        if move is None:
            return None, 0.0
        cd = move[0]
        adds = [cd] if cd not in self.mult else []
        removes = [e] if self.mult[e] == 1 else []
        if self.floor and removes and (len(self.adj[e[0]]) == self.colours or len(self.adj[e[1]]) == self.colours):
            return None, 0.0  # the degree floor forbids it
        w = self.weights
        delta = 0.0
        if w.get("bank"):
            delta += w["bank"] * self.bank.predict([x for x in adds if self.counted(x)],
                                                   [x for x in removes if self.counted(x)])
        if w.get("deficit"):
            k = self.target
            delta += w["deficit"] * (sum(len(self.adj[x]) <= k for r in removes for x in r)
                                     - sum(len(self.adj[x]) < k for a in adds for x in a))
        if w.get("protect"):
            delta += w["protect"] * (sum(x in self.protected for x in removes)
                                     - sum(x in self.protected for x in adds))
        if self.indep is not None and w.get("independence") and (adds or removes):
            ind = self.indep
            if adds and removes:
                self._link(e, False)
                self._link(cd, True)
                gained = ind.pair(*e)
                self._link(cd, False)
                self._link(e, True)
                delta += w["independence"] * (gained - ind.pair(*cd))
            elif adds:
                delta -= w["independence"] * ind.pair(*cd)
            else:
                self._link(e, False)
                gained = ind.pair(*e)
                self._link(e, True)
                delta += w["independence"] * gained
        return move, delta

    # moves -------------------------------------------------------------------
    def flip(self, i, e, move=None):
        """Flip e in layer i. Returns the new diagonal (flip it again to undo) or None."""
        layer = self.layers[i]
        move = move or layer.flip(e)
        if move is None:
            return None
        cd, old, new = move
        layer.apply(e, cd, old, new)
        self._inc(cd)
        self._dec(e)
        return cd

    def transpose(self, i, u, v):
        """Swap labels u and v in layer i only. Its own inverse."""
        swap = {u: v, v: u}
        layer = self.layers[i]
        before = {e for e in layer.ef if u in e or v in e}
        faces = {tuple(sorted(swap.get(x, x) for x in f)) for f in layer.faces}
        self.layers[i] = make_layer(faces, [edge(swap.get(a, a), swap.get(b, b)) for a, b in layer.elist])
        after = {e for e in self.layers[i].ef if u in e or v in e}
        for e in after - before:
            self._inc(e)
        for e in before - after:
            self._dec(e)

    def insert(self, rng):
        """Add vertex n inside a random face of each layer (growth). Not undone."""
        w = self.n
        self.n += 1
        self.adj.append(set())
        self.adjm.append(0)
        self.deficit += self.target
        self.low += 1
        self.indep = None  # sized for the old order: the owner retargets it
        faces = []
        for layer in self.layers:
            e = layer.elist[rng.randrange(len(layer.elist))]
            faces.append(sorted(layer.ef[e])[rng.randrange(2)])
        neighbours = set(faces[0]) | set(faces[1])
        for layer, face in zip(self.layers, faces):
            layer_insert(layer, face, w)
        for x in sorted(neighbours):
            for _ in range((x in faces[0]) + (x in faces[1])):
                self.mult[edge(x, w)] = self.mult.get(edge(x, w), 0) + 1
            self._link(edge(x, w), True)
        self.core |= 1 << w
        self.bank.add_vertex(w, {x for x in neighbours if self.core >> x & 1}, self.colours)
        return w

    # views ------------------------------------------------------------------
    def edges(self):
        return sorted(self.mult)

    def split(self):
        """The disjoint planar partition: E(T0), then the rest of E(T1)."""
        first = sorted(self.layers[0].ef)
        second = sorted(e for e in self.layers[1].ef if e not in self.layers[0].ef)
        return first, second

    def faces(self):
        return [sorted(layer.faces) for layer in self.layers]

    def check(self):
        """Recompute every incremental quantity from scratch and compare. Raises on a mismatch."""
        sets = [check_triangulation(self.n, layer.faces) for layer in self.layers]
        for layer, es in zip(self.layers, sets):
            if set(layer.ef) != es or set(layer.elist) != es or len(layer.elist) != len(es):
                raise AssertionError("layer edge index out of step with its faces")
        mult = Counter(itertools.chain(*sets))
        if dict(mult) != self.mult:
            raise AssertionError("union multiplicities out of step")
        for v in range(self.n):
            ns = {u for e in mult for u in e if v in e and u != v}
            if ns != self.adj[v] or sum(1 << u for u in ns) != self.adjm[v]:
                raise AssertionError("adjacency out of step")
        z = 0
        for e in mult:
            z ^= zkey(e)
        if z != self.zhash:
            raise AssertionError("union hash out of step")
        self.bank.verify([e for e in mult if self.counted(e)])
        if self.deficit != sum(max(0, self.target - len(a)) for a in self.adj):
            raise AssertionError("degree deficit out of step")
        if self.low != sum(len(a) < self.colours for a in self.adj):
            raise AssertionError("low-degree count out of step")
        if self.missing != sum(e not in mult for e in self.protected):
            raise AssertionError("protected-edge count out of step")
        if self.indep is not None and self.indep.count != self.indep.count_all():
            raise AssertionError("independent-set count out of step")
        return True


# --------------------------------------------------------------------------- colouring checks

def k_core(n, adj, k):
    """Bitmask of the vertices left after peeling vertices of degree below k (any k-colouring
    of the rest extends greedily, in reverse peeling order)."""
    degree = [len(a) for a in adj]
    alive = [True] * n
    stack = [v for v in range(n) if degree[v] < k]
    for v in stack:
        alive[v] = False
    while stack:
        v = stack.pop()
        for u in adj[v]:
            if alive[u]:
                degree[u] -= 1
                if degree[u] < k:
                    alive[u] = False
                    stack.append(u)
    return sum(1 << v for v in range(n) if alive[v])


def csr(n, adj):
    offsets, nbrs = [0], []
    for v in range(n):
        nbrs.extend(adj[v])
        offsets.append(len(nbrs))
    return (ctypes.c_int32 * (n + 1))(*offsets), (ctypes.c_int32 * max(1, len(nbrs)))(*nbrs)


def dsatur(n, adj, k, graph=None):
    if NATIVE is not None and k <= 64:
        graph = graph or csr(n, adj)
        out = (ctypes.c_int32 * n)()
        NATIVE.dsatur(n, graph[0], graph[1], k, out)
        return list(out)
    return dsatur_python(n, adj, k)


def tabu_colour(n, adj, k, start, rng, iterations, graph=None):
    """TabuCol from `start`. Returns (colouring, conflicts, iterations used)."""
    if NATIVE is not None:
        graph = graph or csr(n, adj)
        col = (ctypes.c_int32 * n)(*start)
        used = ctypes.c_longlong()
        conflicts = NATIVE.tabu_colour(n, graph[0], graph[1], k, col, iterations, rng.getrandbits(64),
                                       ctypes.byref(used))
        return list(col), conflicts, used.value
    return tabu_python(n, adj, k, start, rng, iterations)


def dsatur_python(n, adj, k):
    colours = [-1] * n
    saturation = [set() for _ in range(n)]
    for _ in range(n):
        v = max((x for x in range(n) if colours[x] < 0), key=lambda x: (len(saturation[x]), len(adj[x])))
        free = next((c for c in range(k) if c not in saturation[v]), None)
        if free is None:
            free = min(range(k), key=lambda c: sum(colours[u] == c for u in adj[v]))
        colours[v] = free
        for u in adj[v]:
            saturation[u].add(free)
    return colours


def tabu_python(n, adj, k, start, rng, iterations):
    col = list(start)
    gamma = [[0] * k for _ in range(n)]
    for v in range(n):
        for u in adj[v]:
            gamma[v][col[u]] += 1
    conflicts = sum(gamma[v][col[v]] for v in range(n)) // 2
    best, best_col = conflicts, list(col)
    tabu = {}
    neighbours = [list(a) for a in adj]
    for step in range(iterations):
        if conflicts == 0:
            return col, 0, step
        moving = [v for v in range(n) if gamma[v][col[v]]]
        choice, choice_delta = None, None
        for v in moving:
            here = gamma[v][col[v]]
            row = gamma[v]
            for c in range(k):
                if c == col[v]:
                    continue
                delta = row[c] - here
                if (tabu.get((v, c), -1) >= step and conflicts + delta >= best):
                    continue
                if choice_delta is None or delta < choice_delta or (delta == choice_delta and rng.random() < 0.3):
                    choice, choice_delta = (v, c), delta
        if choice is None:
            v = rng.choice(moving)
            choice = (v, rng.randrange(k))
            choice_delta = gamma[v][choice[1]] - gamma[v][col[v]]
        v, c = choice
        old = col[v]
        tabu[v, old] = step + 7 + rng.randrange(10) + len(moving) // 2
        col[v] = c
        for u in neighbours[v]:
            gamma[u][old] -= 1
            gamma[u][c] += 1
        conflicts += choice_delta
        if conflicts < best:
            best, best_col = conflicts, list(col)
    return best_col, best, iterations


def sat_colour(n, edges, k, seconds):
    """Exact k-colouring query with a wall-clock limit: ('SAT', colouring) / ('UNSAT', None) / ('UNKNOWN', None)."""
    from pysat.solvers import Glucose4

    nv, clauses, choices, peeled = evidence.colour_formula(n, edges, k)
    chosen = {}
    if choices:
        with Glucose4(bootstrap_with=clauses) as solver:
            done = threading.Event()

            def watch():
                if not done.wait(seconds):
                    solver.interrupt()

            timer = threading.Thread(target=watch, daemon=True)
            timer.start()
            try:
                result = solver.solve_limited(expect_interrupt=True)
            finally:
                done.set()
                timer.join()
            if result is None:
                return "UNKNOWN", None
            if result is False:
                return "UNSAT", None
            model = {x for x in solver.get_model() if x > 0}
        chosen = {v: next(c for c, var in enumerate(row) if var in model) for v, row in choices.items()}
    neighbours = evidence.adjacency(n, edges)
    for v in reversed(peeled):
        blocked = {chosen[u] for u in neighbours[v] if u in chosen}
        chosen[v] = next(c for c in range(k) if c not in blocked)
    colouring = [chosen[v] for v in range(n)]
    evidence.check_colouring(n, edges, colouring, k)
    return "SAT", colouring


def clique_number_at_least(adj, size):
    """Whether the union contains a clique of `size` vertices (small sizes only)."""
    def grow(clique, candidates):
        if len(clique) == size:
            return True
        for v in sorted(candidates):
            if len(clique) + len(candidates) < size:
                return False
            if grow(clique + [v], candidates & adj[v]):
                return True
            candidates = candidates - {v}
        return False
    return grow([], set(range(len(adj))))


# --------------------------------------------------------------------------- certification

def certify(directory, n, first, second, k, checker, seconds=600, ten_seconds=60):
    """Write and check a lower-bound certificate with the solver's evidence code.

    first, second: disjoint planar edge lists. Returns a report; status CERTIFIED only when the
    split and its rotations check, the CNF is regenerated, and drat-trim verifies the trace.
    """
    import networkx as nx
    from pysat.solvers import Glucose4

    if __package__:
        from . import earth_moon_solver as solver
    else:
        import earth_moon_solver as solver
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    edges = evidence.normalize_edges([list(e) for e in first] + [list(e) for e in second], n)
    if set(map(tuple, first)) & set(map(tuple, second)):
        raise ValueError("layers overlap")
    evidence.write_json(directory / "graph.json", {"num_vertices": n, "edges": edges})
    if not solver.try_layers(nx, directory, n, (sorted(map(tuple, first)), sorted(map(tuple, second)))):
        raise ValueError("a layer is not planar")
    report = {"n": n, "m": len(edges), "colours_refuted": k,
              "layer_edge_counts": evidence.check_split(n, edges, directory / "layers.json")}
    nv, clauses, _, _ = evidence.colour_formula(n, edges, k)
    with Glucose4(bootstrap_with=clauses, with_proof=True) as sat:
        done = threading.Event()

        def watch():
            if not done.wait(seconds):
                sat.interrupt()

        timer = threading.Thread(target=watch, daemon=True)
        timer.start()
        try:
            result = sat.solve_limited(expect_interrupt=True)
        finally:
            done.set()
            timer.join()
        if result is None:
            solver.flush_c_streams()
            return dict(report, status="PROOF_TIMEOUT")
        if result:
            solver.flush_c_streams()
            return dict(report, status="COLOURABLE")
        solver.write_proof(directory, f"non{k}", nv, clauses, sat)
    proof = evidence.check_proof(directory, f"non{k}", (nv, clauses), checker, seconds)
    report["proof"] = proof
    report["status"] = "CERTIFIED" if proof["status"] == "VERIFIED" else "PROOF_" + proof["status"]
    if report["status"] == "CERTIFIED":
        report["certified_lower_bound"] = k + 1
        status, colouring = sat_colour(n, edges, k + 1, ten_seconds)
        if status == "SAT":
            evidence.write_json(directory / "coloring.json", colouring)
            report["exact_chromatic_number"] = k + 1
        if k == 9:
            replay = evidence.replay(directory, checker, seconds)
            report["solver_replay_verdict"] = replay["verdict"]
            if replay["verdict"] not in {"EXACT_TEN_BIPLANAR", "BIPLANAR_AT_LEAST_TEN"}:
                report["status"] = "REPLAY_DISAGREES"
    evidence.write_json(directory / "certificate.json", report)
    return report


# --------------------------------------------------------------------------- strategies

STRATEGIES = {
    # Moves only; every legal move is accepted. The control for everything else.
    "random": {"weights": {}, "guided": 0.0},
    # Sulanke / S025 arm A: no independent set of more than `limit` vertices.
    "independence": {"weights": {"independence": 1.0}, "anchors": False, "guided": 0.3},
    # S025 arm A with weight-2 anchors: total weight > K * (largest independent weight).
    "weighted": {"weights": {"independence": 1.0}, "anchors": True, "guided": 0.3},
    # The colouring bank alone.
    "bank": {"weights": {"bank": 1.0}, "guided": 0.4, "focus": 0.5},
    # The bank on the union's K-core only (colourings of it always extend), plus a degree-deficit
    # pull that builds such a core.
    "core": {"weights": {"bank": 1.0, "deficit": 0.5}, "core": True, "guided": 0.4, "focus": 0.5},
    # core, plus a degree floor: once a vertex has degree K it never drops below, so when every
    # vertex is there the whole union is its own K-core for good (the pilot's K = 9 cores collapsed).
    "floor": {"weights": {"bank": 1.0, "deficit": 1.0}, "core": True, "floor": True, "guided": 0.4, "focus": 0.5},
    # Weighted independence led, with the core-aware bank and deficit as lighter terms.
    "hybrid": {"weights": {"independence": 1.0, "bank": 0.25, "deficit": 0.25}, "core": True, "anchors": True,
               "guided": 0.4, "focus": 0.5},
    # Pilot version of hybrid (15 Dec pilot3): bank led, light independence pull.
    "bank+independence": {"weights": {"bank": 1.0, "independence": 0.05}, "anchors": True, "guided": 0.4,
                          "focus": 0.5},
    # Start from a supplied high-chromatic graph and keep its edges while attacking colourings.
    "seeded": {"weights": {"bank": 1.0, "protect": 3.0, "deficit": 1.0}, "core": True, "floor": True, "guided": 0.4,
               "focus": 0.5, "seeded": True},
    # Bank, with a penalty for returning to labelled states already visited.
    "diversity": {"weights": {"bank": 1.0}, "guided": 0.4, "focus": 0.5, "novelty": 0.5},
}
TRANSPOSE, SEQUENCE = 0.04, 0.04


def strategy_config(name, n, colours, alpha_floor=None):
    config = json.loads(json.dumps(STRATEGIES[name]))
    config["name"] = name
    # Szeider: biplanar graphs with alpha <= 2 are 9-colourable, so the real target needs alpha >= 3.
    # Controls can ask for the same floor with fewer colours (campaign setting alpha_floor).
    floor = alpha_floor or (3 if colours >= 9 else 2)
    if "independence" in config["weights"]:
        limit, anchors = independence_limit(n, colours, floor, config.get("anchors"))
        config["independence_limit"], config["anchors_count"] = limit, anchors
    return config


def independence_terms(config, n):
    if "independence_limit" not in config:
        return None
    weights = [2] * config["anchors_count"] + [1] * (n - config["anchors_count"])
    return weights, config["independence_limit"]


# --------------------------------------------------------------------------- one lineage

class Lineage:
    """One search lineage: its state, bank, schedule, counters, checkpoint and reports."""

    def __init__(self, home, spec, campaign):
        self.home = Path(home)
        self.spec = spec
        self.campaign = campaign
        self.colours = campaign["colours"]
        self.rng = random.Random(spec["seed"])
        self.counters = Counter()
        self.metrics = {"best_hardness": [0, 0.0], "certified": [], "exports": 0,
                        "highest_certified_lower_bound": 0, "strategy_changes": 0, "growths": 0,
                        "restarts": 0, "kicks": 0}
        self.visited = OrderedDict()
        self.elite = None
        self.seconds_used = 0.0
        checkpoint = self.home / "state.json"
        if checkpoint.is_file():
            self.load(read_json(checkpoint))
        else:
            self.fresh()

    # setting up ----------------------------------------------------------------
    def fresh(self):
        n = self.spec["order"]
        protected = ()
        if self.spec.get("source", "random") == "random":
            faces = [random_triangulation(n, self.rng), random_triangulation(n, self.rng)]
        else:
            seed = self.load_seed(self.spec["source"])
            n0 = seed["n"]
            faces = [complete_layer(n0, seed["layers"][0], self.rng),
                     complete_layer(n0, seed["layers"][1], self.rng)]
            protected = [tuple(e) for part in seed["layers"] for e in part]
            n = n0
        self.config = self.keep_floor(strategy_config(self.spec["strategy"], n, self.colours,
                                                      self.campaign.get("alpha_floor")))
        self.state = Pair(n, faces[0], faces[1], self.colours, self.config, protected,
                          Bank(self.campaign.get("tau", 2), self.campaign.get("bank_cap", 192)),
                          independence_terms(self.config, n))
        while self.state.n < self.spec["order"]:
            self.grow()
        self.refresh_core()

    def grow(self):
        self.state.insert(self.rng)
        self.metrics["growths"] += 1
        self.retarget(self.config["name"])
        self.refresh_core()

    def retarget(self, name):
        """Rebuild the strategy terms for the current order (independence limits depend on n)."""
        st = self.state
        self.config = self.keep_floor(strategy_config(name, st.n, self.colours, self.campaign.get("alpha_floor")))
        st.weights = self.config["weights"]
        st.floor = self.config.get("floor", False)
        terms = independence_terms(self.config, st.n)
        st.indep = Independence(st.n, st.adjm, *terms) if terms else None

    def load_seed(self, source):
        kind, _, name = source.partition(":")
        if kind == "file":
            n, _, parts = evidence.read_graph(ROOT / name)
            return {"n": n, "layers": [list(map(tuple, p)) for p in parts]}
        if kind == "minus":  # file:path minus one vertex, e.g. minus:validation/sulanke.json:3
            path, _, vertex = name.rpartition(":")
            n, _, parts = evidence.read_graph(ROOT / path)
            v = int(vertex)
            relabel = {u: u - (u > v) for u in range(n) if u != v}
            layers = [[edge(relabel[a], relabel[b]) for a, b in part if v not in (a, b)] for part in parts]
            return {"n": n - 1, "layers": layers}
        if kind == "seed":
            seeds = read_json(Path(self.campaign["seeds"]))
            row = next(s for s in seeds["seeds"] if s["id"] == name)
            return {"n": row["n"], "layers": [list(map(tuple, p)) for p in row["layers"]]}
        raise ValueError(f"unknown seed source {source}")

    def keep_floor(self, config):
        """A lineage that began with the degree floor keeps it, whatever strategy it switches to.

        Without the floor the K-core collapses under peeling cascades (the K = 9 pilots and the
        first hour of the 15 December campaigns), so a switch must not silently drop it.
        """
        if not STRATEGIES.get(self.spec["strategy"], {}).get("floor") or config.get("floor"):
            return config
        weights = dict(config["weights"])
        weights["deficit"] = max(weights.get("deficit", 0.0), 1.0)
        return dict(config, floor=True, core=True, weights=weights)

    def load(self, data):
        self.config = self.keep_floor(data["config"])
        n = data["n"]
        bank = Bank.load(data["bank"], [tuple(e) for e in data["union"]])
        self.state = Pair(n, map(tuple, data["faces"][0]), map(tuple, data["faces"][1]), self.colours,
                          self.config, [tuple(e) for e in data["protected"]], bank,
                          (data["independence"]["weights"], data["independence"]["limit"])
                          if data.get("independence") else None, data["orders"])
        self.visited = OrderedDict((z, c) for z, c in data.get("visited", []))
        state = data["rng"]
        self.rng.setstate((state[0], tuple(state[1]), state[2]))
        self.counters = Counter(data["counters"])
        self.metrics = data["metrics"]
        self.elite = data.get("elite")
        self.seconds_used = data["seconds_used"]
        self.refresh_core()

    def checkpoint(self):
        self.state.check()  # independent recomputation of every invariant before saving
        st = self.state
        data = {"engine": ENGINE, "spec": self.spec, "config": self.config, "n": st.n, "faces": st.faces(),
                "union": st.edges(), "protected": sorted(st.protected), "bank": st.bank.state(),
                "independence": ({"weights": st.indep.weights, "limit": st.indep.limit}
                                 if st.indep is not None else None),
                "orders": [layer.elist for layer in st.layers],
                "visited": list(self.visited.items())[-20000:],
                "rng": self.rng.getstate(), "counters": dict(self.counters), "metrics": self.metrics,
                "elite": self.elite, "seconds_used": self.seconds_used, "saved_utc": now()}
        atomic_json(self.home / "state.json", data)
        self.counters["checkpoints"] += 1

    # moves -------------------------------------------------------------------------
    def metropolis(self, delta, temperature):
        return delta <= 0 or (temperature > 0 and self.rng.random() < math.exp(-delta / temperature))

    def novelty(self, zhash):
        return self.config.get("novelty", 0.0) * self.visited.get(zhash, 0)

    def remember(self, zhash):
        seen = self.visited.get(zhash, 0)
        if seen:
            self.counters["revisits"] += 1
            self.visited.move_to_end(zhash)
        self.visited[zhash] = seen + 1
        if len(self.visited) > 200000:
            self.visited.popitem(last=False)

    def step(self, temperature):
        st, rng = self.state, self.rng
        roll = rng.random()
        self.counters["proposals"] += 1
        if roll < TRANSPOSE or roll < TRANSPOSE + SEQUENCE:
            before = st.energy()
            low_before = st.low
            if roll < TRANSPOSE:
                i = rng.getrandbits(1)
                u, v = rng.sample(range(st.n), 2)
                st.transpose(i, u, v)
                undo = [("t", i, u, v)]
            else:
                undo = []
                for _ in range(2 + rng.randrange(3)):
                    i = rng.getrandbits(1)
                    layer = st.layers[i]
                    e = layer.elist[rng.randrange(len(layer.elist))]
                    move = st.predict_flip(i, e)[0] if st.floor else None
                    cd = st.flip(i, e, move) if (move is not None or not st.floor) else None
                    if cd is not None:
                        undo.append(("f", i, cd))
            delta = st.energy() - before + self.novelty(st.zhash)
            if (not st.floor or st.low <= low_before) and self.metropolis(delta, temperature):
                self.counters["accepted"] += 1
                return True
            for move in reversed(undo):
                if move[0] == "t":
                    st.transpose(*move[1:])
                else:
                    st.flip(move[1], move[2])
            return False
        guided = self.config.get("guided", 0.0) and roll < TRANSPOSE + SEQUENCE + self.config["guided"]
        bank = st.bank
        if guided and bank.zero and rng.random() < self.config.get("focus", 0.0):
            proposals = self.focused(bank)  # attack one surviving colouring directly
            self.counters["focused"] += 1
        else:
            proposals = []
            for _ in range(24 if guided else 1):
                i = rng.getrandbits(1)
                layer = st.layers[i]
                proposals.append((i, layer.elist[rng.randrange(len(layer.elist))]))
        best = None
        for i, e in proposals:
            move, delta = st.predict_flip(i, e)
            if move is None:
                continue
            if self.config.get("novelty"):
                z = st.zhash
                if move[0] not in st.mult:
                    z ^= zkey(move[0])
                if st.mult[e] == 1:
                    z ^= zkey(e)
                delta += self.novelty(z)
            if best is None or delta < best[0] or (delta == best[0] and rng.random() < 0.5):
                best = (delta, i, e, move)
        if best is None:
            return False
        delta, i, e, move = best
        if self.metropolis(delta, temperature):
            st.flip(i, e, move)
            self.counters["accepted"] += 1
            return True
        return False

    def refresh_core(self):
        """Core-aware strategies count conflicts in the union's K-core only (see Pair.set_core)."""
        st = self.state
        if self.config.get("core"):
            mask = k_core(st.n, st.adj, self.colours)
            if mask != st.core:
                st.set_core(mask)
                self.counters["core_changes"] += 1
        elif st.core != (1 << st.n) - 1:
            st.set_core((1 << st.n) - 1)

    def focused(self, bank):
        """Flips, in either layer, whose new diagonal joins two vertices of one class of a survivor."""
        st, rng = self.state, self.rng
        zero = bank.zero
        pick = rng.randrange(zero.bit_count())
        while pick:
            zero &= zero - 1
            pick -= 1
        part = bank.parts[(zero & -zero).bit_length() - 1]
        core = st.core
        out = []
        for i, layer in enumerate(st.layers):
            ef = layer.ef
            for e in layer.elist:
                f1, f2 = ef[e]
                c = f1[0] + f1[1] + f1[2] - e[0] - e[1]
                d = f2[0] + f2[1] + f2[2] - e[0] - e[1]
                if part[c] == part[d] and core >> c & core >> d & 1:
                    out.append((i, e))
        rng.shuffle(out)
        return out[:64]

    def kick(self, flips):
        st = self.state
        for _ in range(flips):
            i = self.rng.getrandbits(1)
            e = st.layers[i].elist[self.rng.randrange(len(st.layers[i].elist))]
            if st.floor:
                move = st.predict_flip(i, e)[0]
                if move is not None:
                    st.flip(i, e, move)
            else:
                st.flip(i, e)
        self.metrics["kicks"] += 1

    # colouring checks ----------------------------------------------------------------
    def colour_check(self, sat_seconds):
        """Is the union K-colourable? Adds colourings to the bank; returns (outcome, hardness)."""
        st, k = self.state, self.colours
        self.counters["checks"] += 1
        self.refresh_core()
        if st.bank.survivors:
            self.counters["checks_survivor"] += 1
            return "COLOURABLE", (0, 0.0)
        edges = st.edges()
        graph = csr(st.n, st.adj) if NATIVE is not None else None
        starts = st.bank.best(2) + [dsatur(st.n, st.adj, k, graph)]
        budget = max(200, 30 * st.n) * (20 if NATIVE is not None else 1)
        for start in starts:
            col, conflicts, used = tabu_colour(st.n, st.adj, k, [c % k for c in start], self.rng, budget, graph)
            if conflicts == 0:
                self.counters["checks_heuristic"] += 1
                self.store(col, edges)
                return "COLOURABLE", (1, used / budget)
        self.counters["sat_calls"] += 1
        began = time.monotonic()
        status, col = sat_colour(st.n, edges, k, sat_seconds)
        spent = time.monotonic() - began
        self.counters["sat_seconds"] += spent
        self.counters["sat_" + status.lower()] += 1
        if status == "SAT":
            self.store(col, edges)
            return "COLOURABLE", (2, spent)
        if status == "UNKNOWN":
            self.export_candidate("sat-timeout")
            return "UNKNOWN", (3, spent)
        return "UNCOLOURABLE", (4, spent)

    def store(self, colouring, edges):
        """Add a colouring and a few nearby samples (recoloured by short tabu runs) to the bank."""
        st, k = self.state, self.colours
        born = self.counters["checks"]
        counted = [e for e in edges if st.counted(e)]
        st.bank.add(colouring, counted, born)
        graph = csr(st.n, st.adj) if NATIVE is not None else None
        for _ in range(self.campaign.get("samples", 2)):
            start = list(colouring)
            for v in self.rng.sample(range(st.n), max(1, st.n // 6)):
                start[v] = self.rng.randrange(k)
            col, conflicts, _ = tabu_colour(st.n, st.adj, k, start, self.rng, 20 * st.n, graph)
            if conflicts == 0:
                st.bank.add(col, counted, born)

    def export_candidate(self, why):
        """Save a candidate the exact check could not decide, in the solver's input format."""
        st = self.state
        first, second = st.split()
        name = f"{st.n}-{len(st.mult)}-{st.zhash:016x}"
        target = Path(self.campaign["home"]) / "exports" / f"{name}.json"
        if target.exists() or self.metrics["exports"] >= self.campaign.get("max_exports", 200):
            return
        atomic_json(target, {"num_vertices": st.n, "edges": [list(e) for e in st.edges()],
                             "edges_part1": [list(e) for e in first], "edges_part2": [list(e) for e in second],
                             "source": f"earth_moon_discovery {ENGINE} lineage {self.spec['id']}",
                             "reason": why, "colours_unresolved": self.colours, "evidence": "none"})
        self.metrics["exports"] += 1

    def certify_current(self):
        """The exact check said UNSAT: recheck the state and write a checked certificate."""
        st = self.state
        st.check()
        first, second = st.split()
        name = f"{st.n}-{len(st.mult)}-{st.zhash:016x}"
        directory = self.home / "certificates" / name
        checker = evidence.find_checker(self.campaign.get("drat_trim"))
        if checker is None:
            raise RuntimeError("drat-trim not found: cannot certify")
        report = certify(directory, st.n, first, second, self.colours, checker,
                         self.campaign.get("proof_seconds", 600))
        report.update(lineage=self.spec["id"], strategy=self.config["name"], found_utc=now(),
                      seconds_into_lineage=round(self.seconds_used, 1), directory=str(directory))
        self.metrics["certified"].append({k: report[k] for k in ("status", "n", "m", "directory",
                                                                   "seconds_into_lineage")})
        if report["status"] == "CERTIFIED":
            self.metrics["highest_certified_lower_bound"] = max(
                self.metrics["highest_certified_lower_bound"], report["certified_lower_bound"])
            if self.colours >= 9:  # a real lower-bound breakthrough: stop everything
                atomic_json(Path(self.campaign["home"]) / BREAKTHROUGH, report)
                (Path(self.campaign["home"]) / STOP_FILE).write_text("breakthrough " + now() + "\n")
        return report

    # stagnation ------------------------------------------------------------------------
    def stagnate(self):
        """No improvement for a while: kick, grow, restart from the elite, or change strategy."""
        policy = self.campaign.get("on_stagnation", ["kick", "grow", "restart", "switch"])
        if not policy:
            return
        action = policy[self.counters["stagnations"] % len(policy)]
        self.counters["stagnations"] += 1
        st = self.state
        limit = self.campaign.get("max_order")
        if action == "grow" and (limit is None or st.n < limit) and \
                private_bytes() < self.campaign.get("memory_bytes", 2**31):
            self.grow()
        elif action == "restart" and self.elite is not None and self.elite["n"] == st.n:
            bank = st.bank
            self.state = Pair(st.n, map(tuple, self.elite["faces"][0]), map(tuple, self.elite["faces"][1]),
                              self.colours, self.config, st.protected, bank,
                              (st.indep.weights, st.indep.limit) if st.indep is not None else None)
            self.refresh_core()
            self.metrics["restarts"] += 1
        elif action == "switch" and self.campaign.get("switch_strategies"):
            names = self.campaign["switch_strategies"]
            name = names[(names.index(self.config["name"]) + 1) % len(names)] \
                if self.config["name"] in names else names[0]
            self.retarget(name)
            st.target = self.colours + self.config.get("slack", 2)
            st.deficit = sum(max(0, st.target - len(a)) for a in st.adj)
            self.metrics["strategy_changes"] += 1
        else:
            self.kick(3 * st.n)

    # main loop ---------------------------------------------------------------------------
    def run(self, deadline, stop_paths, bench=False):
        cfg = self.campaign
        t0, t1, cycle = cfg.get("t0", 1.0), cfg.get("t1", 0.05), cfg.get("cycle_seconds", 30.0)
        fraction = cfg.get("check_fraction", 0.3)
        sat_seconds = cfg.get("sat_seconds", 20.0)
        stagnation = cfg.get("stagnation_seconds", 120.0)
        began = time.monotonic()
        used_before = self.seconds_used
        last_report = last_checkpoint = last_improvement = began
        next_check = began
        moves = 0
        outcome = "DEADLINE"
        while True:
            moves += 1
            if moves % 256 == 0:
                clock = time.monotonic()
                self.seconds_used = used_before + clock - began
                if clock - last_report > cfg.get("report_seconds", 10.0):
                    self.report(clock - began, clock - last_improvement)
                    last_report = clock
                if any(Path(p).exists() for p in stop_paths):
                    outcome = "STOPPED"
                    break
                if time.time() > deadline:
                    break
                if clock - last_checkpoint > cfg.get("checkpoint_seconds", 60.0):
                    self.checkpoint()
                    last_checkpoint = clock
                self.refresh_core()
                if clock - last_improvement > stagnation and not bench:
                    self.stagnate()
                    last_improvement = clock
                if self.counters["accepted"] and self.counters["accepted"] % 2000 < 8:
                    self.state.bank.decay(cfg.get("decay", 0.98))
            temperature = t0 * (t1 / t0) ** (((time.monotonic() - began) % cycle) / cycle)
            accepted = self.step(temperature)
            if not accepted:
                continue
            self.remember(self.state.zhash)
            bank = self.state.bank
            if bank.zero or (bank.lt and time.monotonic() < next_check):
                continue  # a stored colouring still works, or the bank still has a gradient
            # No stored colouring survives. With none nearly alive either (energy zero, a flat
            # landscape) fetch a new one now; otherwise keep checks to their share of the time.
            start = time.monotonic()
            result, hardness = self.colour_check(sat_seconds)
            spent = time.monotonic() - start
            next_check = time.monotonic() + max(0.02, spent * (1 - fraction) / fraction)
            if list(hardness) > list(self.metrics["best_hardness"]):
                if hardness[0] == 2 and self.metrics["best_hardness"][0] < 2:
                    self.export_candidate("tabu-resistant")  # first union whose colouring needed SAT
                self.metrics["best_hardness"] = list(hardness)
                last_improvement = time.monotonic()
                self.elite = {"n": self.state.n, "faces": self.state.faces(), "hardness": list(hardness)}
            if result == "UNCOLOURABLE":
                report = self.certify_current()
                last_improvement = time.monotonic()
                if report["status"] == "CERTIFIED" and (bench or self.colours >= 9):
                    outcome = "CERTIFIED"
                    break
                if self.colours >= 9:
                    # UNSAT without a checked certificate: keep the state, flag it, and stop this
                    # lineage; its next slice tries the proof again. Not evidence.
                    atomic_json(Path(self.campaign["home"]) / f"UNCERTIFIED-{self.spec['id']}.json", report)
                    outcome = "UNSAT_UNCERTIFIED"
                    break
                self.kick(3 * self.state.n)  # a control result is kept; move on rather than re-certify
        self.seconds_used = used_before + time.monotonic() - began
        self.checkpoint()
        self.report(time.monotonic() - began, time.monotonic() - last_improvement, outcome)
        return outcome

    def report(self, elapsed, idle, outcome=None):
        st = self.state
        c = self.counters
        data = {"engine": ENGINE, "lineage": self.spec["id"], "strategy": self.config["name"],
                "seed": self.spec["seed"], "source": self.spec.get("source", "random"),
                "colours": self.colours, "updated_utc": now(), "outcome": outcome,
                "n": st.n, "union_edges": len(st.mult), "shared_edges": sum(m == 2 for m in st.mult.values()),
                "seconds_used": round(self.seconds_used, 1), "seconds_since_improvement": round(idle, 1),
                "proposals": c["proposals"], "accepted": c["accepted"],
                "proposals_per_second": round(c["proposals"] / max(self.seconds_used, 1e-9), 1),
                "checks": c["checks"], "checks_by_surviving_colouring": c["checks_survivor"],
                "checks_by_tabu": c["checks_heuristic"], "sat_calls": c["sat_calls"],
                "sat_sat": c["sat_sat"], "sat_unsat": c["sat_unsat"], "sat_unknown": c["sat_unknown"],
                "sat_seconds": round(c["sat_seconds"], 1), "revisits": c["revisits"],
                "bank": st.bank.summary(), "energy": round(st.energy(), 3),
                "independent_heavy_sets": st.indep.count if st.indep is not None else None,
                "independence_limit": st.indep.limit if st.indep is not None else None,
                "core_vertices": st.core.bit_count(), "degree_deficit": st.deficit,
                "native": NATIVE is not None, "focused": c["focused"], "core_changes": c["core_changes"],
                "private_bytes": private_bytes(), **self.metrics}
        atomic_json(self.home / "progress.json", data)


# --------------------------------------------------------------------------- campaigns

BELOW_NORMAL, NO_WINDOW = 0x4000, 0x08000000
DEFAULTS = {
    "colours": 9, "workers": 2, "lineage_seconds": 3600.0, "slice_seconds": 900.0,
    "orders": [24], "strategies": ["core"], "sources": ["random"], "lineages": 4,
    "sat_seconds": 20.0, "check_fraction": 0.3, "tau": 2, "bank_cap": 192, "samples": 2, "decay": 0.98,
    "t0": 1.0, "t1": 0.05, "cycle_seconds": 30.0, "stagnation_seconds": 120.0,
    "on_stagnation": ["kick", "grow", "restart", "switch"],
    "switch_strategies": ["core", "hybrid", "bank", "diversity"], "max_order": None,
    "memory_bytes": 2 * 2**30, "proof_seconds": 600.0, "report_seconds": 10.0,
    "checkpoint_seconds": 60.0, "max_exports": 200, "bench": False, "seed": 1,
}


def lineage_specs(campaign):
    combos = list(itertools.product(campaign["strategies"], campaign["sources"], campaign["orders"]))
    specs = []
    for index in range(campaign["lineages"]):
        strategy, source, order = combos[index % len(combos)]
        seed = zkey((campaign["seed"], index)) & 0xFFFFFFFF
        specs.append({"id": f"L{index:04d}", "strategy": strategy, "source": source, "order": order,
                      "seed": seed, "replicate": index // len(combos)})
    return specs


def diverse_seeds(path, count, seed=1):
    """Seed ids spread over order bands and contributing directories, round-robin, reproducibly."""
    rows = read_json(path)["seeds"]
    rng = random.Random(seed)
    groups = {}
    for row in rows:
        band = next(i for i, top in enumerate((15, 25, 40, 70, 10**9)) if row["n"] <= top)
        owner = "/".join(row["source"].split("/")[:2])
        groups.setdefault((band, owner), []).append(row["id"])
    for members in groups.values():
        rng.shuffle(members)
    keys = sorted(groups)
    rng.shuffle(keys)
    chosen = []
    while len(chosen) < count and any(groups.values()):
        for key in keys:
            if groups[key] and len(chosen) < count:
                chosen.append(groups[key].pop())
    return chosen


def create_campaign(home, settings):
    home = Path(home).resolve()
    if (home / "campaign.json").exists():
        raise SystemExit(f"{home} already holds a campaign: use resume")
    campaign = dict(DEFAULTS)
    campaign.update({k: v for k, v in settings.items() if v is not None})
    campaign.update(engine=ENGINE, home=str(home), created_utc=now())
    if campaign.get("drat_trim") is None:
        checker = evidence.find_checker(None)
        campaign["drat_trim"] = str(checker) if checker else None
    if campaign.get("seeds") is None and (home / "seeds.json").exists():
        campaign["seeds"] = str(home / "seeds.json")
    sources = []
    for source in campaign["sources"]:
        if source.startswith("diverse:"):
            sources += [f"seed:{i}" for i in diverse_seeds(campaign["seeds"], int(source[8:]), campaign["seed"])]
        else:
            sources.append(source)
    campaign["sources"] = sources
    campaign["specs"] = lineage_specs(campaign)
    atomic_json(home / "campaign.json", campaign)
    return campaign


def stop_paths(home):
    return [Path(home) / STOP_FILE, Path(home) / BREAKTHROUGH]


def worker(home, lineage_id, until):
    """Run one lineage for one slice (called by the supervisor in its own process)."""
    campaign = read_json(Path(home) / "campaign.json")
    spec = next(s for s in campaign["specs"] if s["id"] == lineage_id)
    folder = Path(home) / "lineages" / lineage_id
    folder.mkdir(parents=True, exist_ok=True)
    lineage = Lineage(folder, spec, campaign)
    remaining = campaign["lineage_seconds"] - lineage.seconds_used
    deadline = min(until, time.time() + campaign["slice_seconds"], time.time() + max(0.0, remaining))
    outcome = lineage.run(deadline, stop_paths(home), campaign["bench"])
    if outcome == "CERTIFIED" and campaign["bench"] or lineage.seconds_used >= campaign["lineage_seconds"] - 1:
        atomic_json(folder / "done.json", {"outcome": outcome, "seconds_used": lineage.seconds_used,
                                           "utc": now()})
    return outcome


def alive(pid):
    if not pid:
        return False
    if os.name == "nt":
        kernel = ctypes.windll.kernel32
        handle = kernel.OpenProcess(0x1000, False, int(pid))
        if not handle:
            return False
        code = ctypes.c_ulong()
        kernel.GetExitCodeProcess(handle, ctypes.byref(code))
        kernel.CloseHandle(handle)
        return code.value == 259
    try:
        os.kill(int(pid), 0)
        return True
    except OSError:
        return False


def supervise(home, hours):
    """Keep `workers` lineage slices running until the deadline, STOP or a breakthrough."""
    home = Path(home).resolve()
    campaign = read_json(home / "campaign.json")
    deadline = time.time() + 3600 * hours
    atomic_json(home / "supervisor.json", {"pid": os.getpid(), "started_utc": now(), "hours": hours,
                                           "deadline_utc": time.strftime("%Y-%m-%d %H:%M:%SZ",
                                                                         time.gmtime(deadline))})
    running, crashes = {}, Counter()
    script = Path(__file__).resolve()
    stopping = False
    while True:
        for lid, process in list(running.items()):
            code = process.poll()
            if code is not None:
                del running[lid]
                if code:
                    crashes[lid] += 1
        stopping = stopping or time.time() > deadline - 5 or any(p.exists() for p in stop_paths(home))
        if not stopping:
            for spec in pick(home, campaign, running, crashes, campaign["workers"] - len(running)):
                folder = home / "lineages" / spec["id"]
                folder.mkdir(parents=True, exist_ok=True)
                log = (folder / "worker.log").open("a", encoding="utf-8")
                running[spec["id"]] = subprocess.Popen(
                    [sys.executable, "-u", str(script), "worker", str(home), spec["id"], "--until", str(deadline)],
                    cwd=str(ROOT), stdout=log, stderr=subprocess.STDOUT,
                    creationflags=(BELOW_NORMAL | NO_WINDOW) if os.name == "nt" else 0)
                log.close()
        summary = write_report(home, campaign, running, crashes)
        if not running and (stopping or summary["lineages_open"] == 0):
            break
        time.sleep(2)
    write_report(home, campaign, running, crashes, final=True)


def pick(home, campaign, running, crashes, count):
    """Open lineages, least-run first, so more lineages than workers share time fairly."""
    if count <= 0:
        return []
    options = []
    for spec in campaign["specs"]:
        folder = home / "lineages" / spec["id"]
        if spec["id"] in running or (folder / "done.json").exists() or crashes[spec["id"]] > 3:
            continue
        used = read_json(folder / "progress.json")["seconds_used"] if (folder / "progress.json").exists() else 0
        options.append((used, spec["id"], spec))
    return [spec for _, _, spec in sorted(options)[:count]]


def write_report(home, campaign, running, crashes, final=False):
    rows = []
    for spec in campaign["specs"]:
        folder = home / "lineages" / spec["id"]
        row = {"id": spec["id"], "strategy": spec["strategy"], "source": spec["source"], "order": spec["order"],
               "running": spec["id"] in running, "done": (folder / "done.json").exists(),
               "crashes": crashes[spec["id"]]}
        if (folder / "progress.json").exists():
            try:
                row["progress"] = read_json(folder / "progress.json")
            except (OSError, ValueError):
                pass
        rows.append(row)
    progress = [r["progress"] for r in rows if "progress" in r]
    certificates = [c for p in progress for c in p.get("certified", [])]
    data = {
        "engine": ENGINE, "updated_utc": now(), "final": final, "home": str(home),
        "colours_refuted_target": campaign["colours"],
        "breakthrough": read_json(home / BREAKTHROUGH) if (home / BREAKTHROUGH).exists() else None,
        "stop_requested": (home / STOP_FILE).exists(),
        "uncertified_unsat_hits": sorted(x.name for x in home.glob("UNCERTIFIED-*.json")),
        "workers": campaign["workers"], "running": sorted(running),
        "lineages": len(rows), "lineages_open": sum(not r["done"] and r["crashes"] <= 3 for r in rows),
        "highest_certified_lower_bound": max([p.get("highest_certified_lower_bound", 0) for p in progress] or [0]),
        "certificates": len([c for c in certificates if c["status"] == "CERTIFIED"]),
        "uncertified_unsat": len([c for c in certificates if c["status"] != "CERTIFIED"]),
        "exports": sum(p.get("exports", 0) for p in progress),
        "proposals": sum(p.get("proposals", 0) for p in progress),
        "proposals_per_second": round(sum(p.get("proposals_per_second", 0) for p in progress
                                          if p["lineage"] in running), 1),
        "sat_calls": sum(p.get("sat_calls", 0) for p in progress),
        "sat_unknown": sum(p.get("sat_unknown", 0) for p in progress),
        "orders_now": sorted({p["n"] for p in progress}),
        "best_hardness": max([p.get("best_hardness", [0, 0]) for p in progress] or [[0, 0]]),
        "survivors_now": {p["lineage"]: p["bank"]["survivors"] for p in progress},
        "seconds_since_improvement": {p["lineage"]: p["seconds_since_improvement"] for p in progress},
        "rows": [{k: v for k, v in r.items() if k != "progress"} | (
            {k: r["progress"][k] for k in ("n", "union_edges", "strategy", "seconds_used", "outcome",
                                           "best_hardness", "proposals_per_second", "revisits",
                                           "independent_heavy_sets", "highest_certified_lower_bound")}
            | {"survivors": r["progress"]["bank"]["survivors"], "bank_size": r["progress"]["bank"]["size"]}
            if "progress" in r else {}) for r in rows],
    }
    atomic_json(home / "report.json", data)
    return data


def start_detached(home, hours):
    """Start the supervisor outside this console (survives the app) at below-normal priority."""
    script = Path(__file__).resolve()
    line = f'"{sys.executable}" -u "{script}" supervise "{Path(home).resolve()}" --hours {hours}'
    if os.name != "nt":
        subprocess.Popen(line, shell=True, cwd=str(ROOT), start_new_session=True)
        return
    escaped = line.replace("'", "''")
    subprocess.run(["powershell", "-NoProfile", "-Command",
                    "Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments "
                    f"@{{CommandLine = '{escaped}'; CurrentDirectory = '{ROOT}'}} | Out-Null"], check=True)


def status(home):
    home = Path(home)
    report = read_json(home / "report.json") if (home / "report.json").exists() else {}
    supervisor = read_json(home / "supervisor.json") if (home / "supervisor.json").exists() else {}
    keys = ("updated_utc", "final", "breakthrough", "uncertified_unsat_hits", "stop_requested", "running", "lineages", "lineages_open",
            "highest_certified_lower_bound", "certificates", "uncertified_unsat", "exports",
            "proposals_per_second", "sat_calls", "sat_unknown", "orders_now", "best_hardness")
    out = {"supervisor_alive": alive(supervisor.get("pid")), "supervisor": supervisor,
           **{k: report.get(k) for k in keys}}
    print(json.dumps(out, indent=1))
    return out


# --------------------------------------------------------------------------- seeds

def two_layer_records(data, depth=0):
    """(n, layer, layer) triples in a JSON value, in the repository's three layer formats.

    edges_part1/edges_part2 or E1/E2 (the solver's format), pages = [edges, edges] (Agents A
    and B), or rot = two rotation systems (Agent C). Layers may share edges here; the second
    loses them. A record marked incomplete or with unplaced edges is skipped.
    """
    if isinstance(data, list):
        if depth < 2:
            for item in data[:400]:
                yield from two_layer_records(item, depth + 1)
        return
    if not isinstance(data, dict):
        return
    if data.get("pages_complete") is False or data.get("unplaced"):
        return
    n = data.get("num_vertices", data.get("n"))
    found = None
    for first, second in (("edges_part1", "edges_part2"), ("E1", "E2")):
        if first in data and second in data:
            found = (data[first], data[second])
    if found is None and isinstance(data.get("pages"), list) and len(data["pages"]) == 2:
        found = tuple(data["pages"])
    if found is None and isinstance(data.get("rot"), list) and len(data["rot"]) == 2:
        layers = []
        for rotation in data["rot"]:
            rows = rotation.items() if isinstance(rotation, dict) else enumerate(rotation)
            layers.append([[int(v), int(u)] for v, row in rows for u in row if int(v) < int(u)])
        found = tuple(layers)
    if found is None:
        for value in data.values():
            if isinstance(value, (dict, list)) and depth < 2:
                yield from two_layer_records(value, depth + 1)
        return
    try:
        first = [tuple(e) for e in evidence.normalize_edges([list(e) for e in found[0]])]
        second = [tuple(e) for e in evidence.normalize_edges([list(e) for e in found[1]]) if tuple(e) not in set(first)]
    except (ValueError, TypeError, AttributeError):
        return
    top = max((v for e in first + second for v in e), default=-1) + 1
    n = n if isinstance(n, int) and n >= top else top
    if "edges" in data and isinstance(data["edges"], list):
        try:
            if [tuple(e) for e in evidence.normalize_edges(data["edges"])] != sorted(set(first) | set(second)):
                return  # the pages do not cover the stated graph
        except (ValueError, TypeError, AttributeError):
            return
    yield n, first, second


def harvest(home, limit_vertices=160, sat_seconds=30.0, colours=8, paths=None):
    """Collect tracked two-layer graphs that need more than `colours` colours, as seeds.

    Each seed is checked here: both layers planar (NetworkX) and the union not
    `colours`-colourable by an exact SAT query. Seeds are inputs, not evidence; their sources
    keep their own certificates. Duplicates are dropped by Weisfeiler-Lehman hash.
    """
    import networkx as nx

    home = Path(home)
    if paths is None:
        listed = subprocess.run(["git", "ls-files", "*.json"], cwd=ROOT, capture_output=True, text=True,
                                check=True).stdout.split()
        paths = [p for p in listed if not p.startswith("artifacts/")]
    seeds, seen, skipped = [], {}, Counter()
    for relative in paths:
        path = ROOT / relative
        try:
            text = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError):
            continue
        if not any(key in text for key in ('"edges_part1"', '"E1"', '"pages"', '"rot"')):
            continue
        try:
            records = list(two_layer_records(json.loads(text)))
        except (ValueError, TypeError, KeyError, AttributeError, RecursionError):
            skipped["unreadable"] += 1
            continue
        for index, (n, first, second) in enumerate(records):
            if n > limit_vertices or n < 4:
                skipped["too large or small"] += 1
                continue
            if not all(nx.check_planarity(nx.Graph(list(map(tuple, part))))[0] for part in (first, second)):
                skipped["a layer is not planar"] += 1
                continue
            edges = sorted(set(first) | set(second))
            graph = nx.Graph(list(map(tuple, edges)))
            graph.add_nodes_from(range(n))
            key = nx.weisfeiler_lehman_graph_hash(graph, iterations=4)
            if key in seen:
                if seen[key] is not None:
                    seen[key]["duplicates"].append(relative)
                continue
            status, _ = sat_colour(n, edges, colours, sat_seconds)
            if status != "UNSAT":
                skipped[f"{colours}-colouring {status.lower()}"] += 1
                seen[key] = None
                continue
            row = {"id": f"S{len(seeds):03d}", "n": n, "m": len(edges),
                   "source": relative + (f"#{index}" if len(records) > 1 else ""),
                   "layers": [sorted(map(list, first)), sorted(map(list, second))],
                   "checked": f"layers planar; not {colours}-colourable (SAT, unproved here)",
                   "wl_hash": key, "duplicates": []}
            seen[key] = row
            seeds.append(row)
    data = {"engine": ENGINE, "created_utc": now(), "colours_refuted": colours, "seeds": seeds,
            "skipped": dict(skipped)}
    atomic_json(home / "seeds.json", data)
    return data


# --------------------------------------------------------------------------- benchmarks

def describe_certificate(directory, colours):
    """Facts about a certified graph for the benchmark table (NetworkX and SAT; not evidence).

    The core is found by deleting vertices, least degree first, while an exact SAT query still
    says the rest is not `colours`-colourable: a vertex-minimal subgraph that needs colours + 1.
    """
    import networkx as nx

    n, edges, _ = evidence.read_graph(Path(directory) / "graph.json")
    keep = list(range(n))
    degree = Counter(v for e in edges for v in e)
    for v in sorted(range(n), key=lambda x: degree[x]):
        trial = [u for u in keep if u != v]
        index = {u: i for i, u in enumerate(trial)}
        sub = [(index[x], index[y]) for x, y in edges if x in index and y in index]
        if sat_colour(len(trial), sub, colours, 30)[0] == "UNSAT":
            keep = trial
    index = {u: i for i, u in enumerate(keep)}
    core = nx.Graph([(index[x], index[y]) for x, y in edges if x in index and y in index])
    sulanke = nx.disjoint_union(nx.complete_graph(6), nx.cycle_graph(5))
    sulanke.add_edges_from((x, y) for x in range(6) for y in range(6, 11))
    return {"n": n, "m": len(edges), "core_n": core.number_of_nodes(), "core_m": core.number_of_edges(),
            "core_clique_number": max(len(c) for c in nx.find_cliques(core)),
            "core_independence_number": max(len(c) for c in nx.find_cliques(nx.complement(core))),
            "core_is_K6_join_C5": core.number_of_nodes() == 11 and nx.is_isomorphic(core, sulanke),
            "core_wl_hash": nx.weisfeiler_lehman_graph_hash(core, iterations=4)}


def bench_summary(home):
    home = Path(home)
    campaign = read_json(home / "campaign.json")
    arms = {}
    for spec in campaign["specs"]:
        folder = home / "lineages" / spec["id"]
        if not (folder / "progress.json").exists():
            continue
        p = read_json(folder / "progress.json")
        arm = arms.setdefault(f'{spec["strategy"]} | {spec["source"]} | n={spec["order"]}', {
            "lineages": 0, "certified": 0, "seconds": [], "time_to_certificate": [], "proposals_per_second": [],
            "sat_calls": 0, "sat_unknown": 0, "graphs": []})
        arm["lineages"] += 1
        arm["seconds"].append(p["seconds_used"])
        arm["proposals_per_second"].append(p["proposals_per_second"])
        arm["sat_calls"] += p["sat_calls"]
        arm["sat_unknown"] += p["sat_unknown"]
        good = [c for c in p["certified"] if c["status"] == "CERTIFIED"]
        if good:
            arm["certified"] += 1
            arm["time_to_certificate"].append(good[0]["seconds_into_lineage"])
            arm["graphs"].append(describe_certificate(good[0]["directory"], campaign["colours"]) | {"lineage": spec["id"]})
    for arm in arms.values():
        times = sorted(arm["time_to_certificate"])
        arm["median_time_to_certificate"] = times[len(times) // 2] if times else None
        arm["distinct_certified_cores"] = len({g["core_wl_hash"] for g in arm["graphs"]})
        arm["mean_proposals_per_second"] = round(sum(arm["proposals_per_second"]) / len(arm["proposals_per_second"]), 1)
        arm["budget_seconds"] = campaign["lineage_seconds"]
    data = {"engine": ENGINE, "utc": now(), "colours_refuted": campaign["colours"], "arms": arms}
    atomic_json(home / "bench.json", data)
    return data


# --------------------------------------------------------------------------- command line

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    def campaign_options(p):
        p.add_argument("home")
        p.add_argument("--colours", type=int, help="colours to refute (9 = the real target, 8 = control)")
        p.add_argument("--workers", type=int)
        p.add_argument("--lineages", type=int)
        p.add_argument("--orders", type=lambda s: [int(x) for x in s.split(",")])
        p.add_argument("--strategies", type=lambda s: s.split(","))
        p.add_argument("--sources", type=lambda s: s.split(","),
                       help="random, seed:ID or diverse:N (from seeds.json), file:PATH or minus:PATH:VERTEX")
        p.add_argument("--lineage-seconds", type=float, dest="lineage_seconds")
        p.add_argument("--slice-seconds", type=float, dest="slice_seconds")
        p.add_argument("--sat-seconds", type=float, dest="sat_seconds")
        p.add_argument("--max-order", type=int, dest="max_order")
        p.add_argument("--alpha-floor", type=int, dest="alpha_floor",
                       help="smallest independence limit for the independence objectives (default 3 for 9+ colours)")
        p.add_argument("--memory-mb", type=int, dest="memory_mb")
        p.add_argument("--seed", type=int)
        p.add_argument("--seeds", help="seed file (default HOME/seeds.json)")
        p.add_argument("--drat-trim", dest="drat_trim")
        p.add_argument("--no-stagnation", action="store_true", help="fixed order and strategy (benchmarks)")
        p.add_argument("--hours", type=float, default=1.0, help="wall-clock limit for this invocation")
        p.add_argument("--detach", action="store_true", help="start the supervisor in the background")

    run = sub.add_parser("run", help="create a campaign and supervise it")
    campaign_options(run)
    bench = sub.add_parser("bench", help="a matched benchmark: each lineage stops at its first certificate")
    campaign_options(bench)
    for name in ("resume", "supervise"):
        p = sub.add_parser(name, help="continue a campaign" if name == "resume" else argparse.SUPPRESS)
        p.add_argument("home")
        p.add_argument("--hours", type=float, default=1.0)
        p.add_argument("--detach", action="store_true")
    for name in ("status", "stop", "summary"):
        sub.add_parser(name).add_argument("home")
    w = sub.add_parser("worker", help=argparse.SUPPRESS)
    w.add_argument("home")
    w.add_argument("lineage")
    w.add_argument("--until", type=float, required=True)
    h = sub.add_parser("harvest", help="collect validated seeds from tracked two-layer graphs")
    h.add_argument("home")
    h.add_argument("--colours", type=int, default=8, help="keep graphs that are not this-colourable")
    h.add_argument("--max-vertices", type=int, default=120)
    h.add_argument("--sat-seconds", type=float, default=30.0)
    c = sub.add_parser("certify", help="certify a two-layer graph file independently of a campaign")
    c.add_argument("graph")
    c.add_argument("directory")
    c.add_argument("--colours", type=int, default=9)
    c.add_argument("--drat-trim")
    args = parser.parse_args(argv)

    if args.command in ("run", "bench"):
        settings = {k: getattr(args, k) for k in DEFAULTS if hasattr(args, k)}
        settings["seeds"], settings["drat_trim"] = args.seeds, args.drat_trim
        settings["alpha_floor"] = args.alpha_floor
        if args.memory_mb:
            settings["memory_bytes"] = args.memory_mb * 2**20
        if args.command == "bench":
            settings["bench"] = True
        if args.no_stagnation or args.command == "bench":
            settings["on_stagnation"] = ["kick", "restart"]
        if args.command == "bench" and args.lineage_seconds:
            settings["slice_seconds"] = args.lineage_seconds + 60
        campaign = create_campaign(args.home, settings)
        print(f"campaign {campaign['home']}: {len(campaign['specs'])} lineages, {campaign['workers']} workers")
    if args.command in ("run", "bench", "resume", "supervise"):
        if args.command == "resume":
            stop = Path(args.home) / STOP_FILE
            if (Path(args.home) / BREAKTHROUGH).exists():
                raise SystemExit("a breakthrough is recorded: replay it before resuming")
            if stop.exists():
                stop.unlink()
        if getattr(args, "detach", False) and args.command != "supervise":
            start_detached(args.home, args.hours)
            print("supervisor started in the background; see status")
            return 0
        supervise(args.home, args.hours)
        if read_json(Path(args.home) / "campaign.json")["bench"]:
            print(json.dumps(bench_summary(args.home), indent=1))
        else:
            status(args.home)
    elif args.command == "worker":
        print(now(), args.lineage, worker(args.home, args.lineage, args.until), flush=True)
    elif args.command == "status":
        status(args.home)
    elif args.command == "stop":
        (Path(args.home) / STOP_FILE).write_text("stop requested " + now() + "\n")
        print("STOP written; workers checkpoint and exit within seconds")
    elif args.command == "summary":
        print(json.dumps(bench_summary(args.home), indent=1))
    elif args.command == "harvest":
        data = harvest(args.home, args.max_vertices, args.sat_seconds, args.colours)
        print(json.dumps({"seeds": len(data["seeds"]), "skipped": data["skipped"],
                          "orders": sorted(s["n"] for s in data["seeds"])}, indent=1))
    elif args.command == "certify":
        n, _, layers = evidence.read_graph(Path(args.graph))
        if layers is None:
            raise SystemExit("the graph file needs two edge layers")
        checker = evidence.find_checker(args.drat_trim)
        print(json.dumps(certify(args.directory, n, layers[0], layers[1], args.colours, checker), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
