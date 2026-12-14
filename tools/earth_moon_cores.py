"""Strip spare edges from queue graphs and group graphs that share a core.

A core is what is left of a graph after removing vertices and edges it can lose
while still having no nine-colouring. Refuting a core refutes every graph that
contains it; a biplanar core with no nine-colouring is itself a witness.

Stripping is a heuristic choice of what to search. Nothing here is evidence: the
solver proves the core's colour bound afresh, and a core's refutation reaches a
queue graph only through a vertex map checked by `evidence.check_embedding`.
"""

from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import threading
import time
import warnings

if __package__:
    from . import earth_moon_certificate as evidence, earth_moon_solver as solver
else:
    import earth_moon_certificate as evidence
    import earth_moon_solver as solver

COLOURS = 9
TRY_SECONDS = 1  # per colouring query at first; undecided edges are retried with more
STRIP_SECONDS = 60
IMPORT_LIMIT = 50000  # cuts carried from members into a new core search


def nine_colouring(n, edges, seconds=TRY_SECONDS):
    """Return a nine-colouring, False when there is none, or None when undecided.

    A timer interrupts the solver. PySAT's `conf_budget` is not reliable here: it
    passes the limit through a C long, and on Windows the solver overruns it.
    """
    from pysat.solvers import Glucose4

    _, clauses, choices, peeled = evidence.colour_formula(n, edges, COLOURS)
    chosen = {}
    if choices:
        with Glucose4(bootstrap_with=clauses) as sat:
            timer = threading.Timer(max(0.01, seconds), sat.interrupt)
            timer.start()
            try:
                answer = sat.solve_limited(expect_interrupt=True)
            finally:
                timer.cancel()
                timer.join()  # it must not fire once the solver is deleted
            if answer is None:
                return None
            if not answer:
                return False
            model = {literal for literal in sat.get_model() if literal > 0}
        chosen = {v: next(c for c, var in enumerate(row) if var in model)
                  for v, row in choices.items()}
    neighbors = evidence.adjacency(n, edges)
    for v in reversed(peeled):
        blocked = {chosen[u] for u in neighbors[v] if u in chosen}
        chosen[v] = next(c for c in range(COLOURS) if c not in blocked)
    return [chosen[v] for v in range(n)]


def reduce(n, edges):
    """Drop vertices that never matter to nine-colouring. Exact, with no solver.

    A vertex with fewer than nine neighbours can be coloured last. One whose
    neighbours all adjoin another vertex can copy that vertex's colour.
    """
    neighbors = evidence.adjacency(n, edges)
    waiting = set(range(n))
    while waiting:
        v = waiting.pop()
        near = neighbors[v]
        if near and (len(near) < COLOURS
                     or len(set.intersection(*(neighbors[u] for u in near))) > 1):
            for u in near:
                neighbors[u].discard(v)
                waiting.add(u)
                waiting.update(neighbors[u])  # their neighbourhood may now be covered
            neighbors[v] = set()
    return [(a, b) for a, b in edges if b in neighbors[a]]


def _spread(n, edges, word, essential):
    """From a colouring with one clash, certify more edges as essential.

    The graph without its clashing edge is nine-colourable. Recolouring one end of
    the clash to a colour held by exactly one neighbour moves the clash there.
    """
    clashes = [e for e in edges if word[e[0]] == word[e[1]]]
    if len(clashes) != 1:
        raise AssertionError("expected exactly one clash")
    neighbors = evidence.adjacency(n, edges)
    essential.add(clashes[0])
    stack = [(clashes[0], list(word))]
    while stack:
        edge, colours = stack.pop()
        for x in edge:
            holders = [[] for _ in range(COLOURS)]
            for y in neighbors[x]:
                holders[colours[y]].append(y)
            for c in range(COLOURS):
                if c == colours[x] or len(holders[c]) != 1:
                    continue
                moved = tuple(sorted((x, holders[c][0])))
                if moved not in essential:
                    essential.add(moved)
                    word = list(colours)
                    word[x] = c
                    stack.append((moved, word))


def strip(n, edges, seconds=STRIP_SECONDS):
    """Remove vertices, then edges, while the rest still has no nine-colouring.

    Returns the kept edges, how many are known to be essential, and whether a
    solver answer (not a proof) says the kept graph has no nine-colouring.
    """
    deadline = time.monotonic() + seconds
    edges = [tuple(sorted(e)) for e in edges]
    given, essential = tuple(edges), set()
    late = lambda: time.monotonic() > deadline  # noqa: E731
    allowed = lambda most: min(most, deadline - time.monotonic())  # noqa: E731
    colourable = {"kept": given, "essential": 0, "needs_ten": False}
    edges = reduce(n, edges)
    whole = nine_colouring(n, edges, allowed(TRY_SECONDS))
    if whole:
        return colourable
    needs_ten = whole is False
    for v in range(n):
        if late():
            break
        rest = [e for e in edges if v not in e]
        if len(rest) == len(edges):
            continue
        word = nine_colouring(n, rest, allowed(TRY_SECONDS))
        if word is False:
            edges, needs_ten = reduce(n, rest), True
        elif word:
            holders = [[] for _ in range(COLOURS)]
            for a, b in edges:
                if v in (a, b):
                    u = b if a == v else a
                    holders[word[u]].append(u)
            if not all(holders):
                return colourable
            for c, near in enumerate(holders):
                if len(near) == 1 and tuple(sorted((v, near[0]))) not in essential:
                    moved = list(word)
                    moved[v] = c
                    _spread(n, edges, moved, essential)
    patience = TRY_SECONDS
    while not late() and not essential.issuperset(edges):
        for e in list(edges):
            if late():
                break
            if e in essential or e not in edges:
                continue
            rest = [f for f in edges if f != e]
            word = nine_colouring(n, rest, allowed(patience))
            if word is False:
                edges, needs_ten = reduce(n, rest), True
            elif word:
                if word[e[0]] != word[e[1]]:
                    return colourable
                _spread(n, edges, word, essential)
        patience *= 8
    return {"kept": tuple(edges), "essential": len(essential & set(edges)), "needs_ten": needs_ten}


def _strip_input(job):
    key, path, seconds = job
    n, edges, _ = evidence.read_graph(path)
    result = strip(n, edges, seconds)
    labels = sorted({v for e in result["kept"] for v in e})
    index = {v: i for i, v in enumerate(labels)}
    core = sorted(tuple(sorted((index[a], index[b]))) for a, b in result["kept"])
    return key, {"labels": labels, "edges": core, "spare": len(edges) - len(core),
                 "essential": result["essential"], "needs_ten": result["needs_ten"]}


def _graph(edges):
    import networkx as nx

    return nx.Graph(list(map(tuple, edges)))


def _fingerprint(edges):
    import networkx as nx

    graph = _graph(edges)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return f"{len(graph)}-{graph.size()}-{nx.weisfeiler_lehman_graph_hash(graph, iterations=4)}"


def _refine(graphs, colours):
    """Split colour classes by neighbour colours, with the same names in both graphs.

    Returns None as soon as the two graphs have different class sizes.
    """
    classes = 0
    while True:
        rows = [{v: (row[v], tuple(sorted(row[u] for u in g[v]))) for v in g}
                for g, row in zip(graphs, colours)]
        if Counter(rows[0].values()) != Counter(rows[1].values()):
            return None
        names = {signature: i for i, signature in enumerate(sorted(set(rows[0].values())))}
        colours = [{v: names[signature] for v, signature in row.items()} for row in rows]
        if len(names) == classes:
            return colours
        classes = len(names)


def isomorphism(a, b):
    """A vertex map from graph `a` onto graph `b`, or None when there is none.

    Exact. networkx's VF2++ can run for hours on two symmetric blow-ups of different
    graphs; fixing a vertex and splitting the classes again separates them at once.
    """
    if len(a) != len(b) or a.size() != b.size():
        return None

    def search(colours):
        colours = _refine((a, b), colours)
        if colours is None:
            return None
        cells = defaultdict(lambda: ([], []))
        for side in (0, 1):
            for v, colour in colours[side].items():
                cells[colour][side].append(v)
        open_cells = [cell for cell in cells.values() if len(cell[0]) > 1]
        if not open_cells:
            mapping = {left[0]: right[0] for left, right in cells.values()}
            return mapping if all(b.has_edge(mapping[u], mapping[v]) for u, v in a.edges) else None
        left, right = min(open_cells, key=lambda cell: len(cell[0]))
        tried = []
        for w in right:
            # Swapping two vertices with the same neighbours changes nothing, so one of them will do.
            if any(set(b[w]) - {u} == set(b[u]) - {w} for u in tried):
                continue
            tried.append(w)
            match = search([{**colours[0], left[0]: -1}, {**colours[1], w: -1}])
            if match is not None:
                return match
        return None

    return search([dict.fromkeys(a, 0), dict.fromkeys(b, 0)])


class Cores:
    """The queue's cores, saved in `cores/cores.json`; one input file per shared core."""

    def __init__(self, directory):
        self.directory = directory
        self.home = directory / "cores"
        self.path = self.home / "cores.json"
        self.cores = evidence.read_json(self.path)["cores"] if self.path.is_file() else []
        self._index()

    def _index(self):
        self.by_key, self.by_member = defaultdict(list), {}
        for core in self.cores:
            self.by_key[core["key"]].append(core)
            for member in core["members"]:
                self.by_member[member] = core

    def save(self):
        self.home.mkdir(exist_ok=True)
        evidence.write_json(self.path, {"schema": 1, "cores": self.cores})

    def _join(self, entry, found):
        """Put an entry in the core isomorphic to its stripped graph, or start one."""
        key = _fingerprint(found["edges"])
        for core in self.by_key[key]:
            match = isomorphism(_graph(core["edges"]), _graph(found["edges"]))
            if match is not None:
                mapping = [found["labels"][match[v]] for v in range(core["vertices"])]
                core["needs_ten"] = core["needs_ten"] or found["needs_ten"]
                break
        else:
            number = 1 + max((int(c["id"].split("-")[1]) for c in self.cores), default=0)
            core = {"id": f"core-{number:04d}-{len(found['labels'])}-{len(found['edges'])}", "key": key,
                    "vertices": len(found["labels"]), "edges": found["edges"], "members": {},
                    "needs_ten": found["needs_ten"], "rejected": False}
            mapping = found["labels"]
            self.cores.append(core)
            self.by_key[key].append(core)
        core["members"][entry["id"]] = {"map": mapping, "spare": found["spare"],
                                        "unsettled": len(found["edges"]) - found["essential"],
                                        "input_sha256": entry["input_sha256"]}
        self.by_member[entry["id"]] = core

    def prepare(self, entries, processes, seconds=STRIP_SECONDS, stopped=lambda: False, say=None):
        """Strip and group the entries not seen before. Returns how many were added."""
        new = [e for e in entries if e["id"] not in self.by_member]
        if not new:
            return 0
        found, failed = {}, 0
        with ProcessPoolExecutor(max_workers=max(1, min(processes, len(new)))) as pool:
            jobs = [pool.submit(_strip_input, (e["id"], self.directory / e["input"], seconds))
                    for e in new]
            for done, job in enumerate(as_completed(jobs), 1):
                try:
                    key, result = job.result()
                    found[key] = result
                except Exception as exc:  # stripping is optional; search the graph whole
                    failed += 1
                    if say and failed == 1:
                        say(f"stripping failed, searching whole: {type(exc).__name__}: {exc}")
                if say and done % 50 == 0:
                    say(f"stripped {done} of {len(new)} graphs")
                if stopped():
                    for other in jobs:
                        other.cancel()
                    break
        for entry in new:  # queue order, so core numbers do not depend on timing
            if entry["id"] in found:
                self._join(entry, found[entry["id"]])
        if found:
            self.save()
        return len(found)

    def shared(self, entry_id):
        """The core to search in place of this entry, or None to search the entry itself."""
        core = self.by_member.get(entry_id)
        if core is None or core["rejected"]:
            return None
        if len(core["members"]) == 1 and not core["members"][entry_id]["spare"]:
            return None
        return core

    def unit(self, core, by_id):
        """A queue-entry-shaped record for searching a core."""
        path = self.home / f"{core['id']}.json"
        if not path.is_file():
            evidence.write_json(path, {"num_vertices": core["vertices"], "edges": core["edges"]})
        members = [by_id[m] for m in core["members"]]
        opened = any(m["documented_open"] for m in members)
        return {"id": core["id"], "input": path.relative_to(self.directory).as_posix(),
                "input_sha256": evidence.digest(path), "vertices": core["vertices"],
                "edges": len(core["edges"]), "documented_open": opened,
                # A core known to need ten colours is cheap to prove; do that first.
                "has_ten_colouring": not core["needs_ten"] and any(m["has_ten_colouring"] for m in members),
                "core": core}

    def reject(self, core):
        """The solver found a nine-colouring, so the stripping was wrong. Use the originals."""
        core["rejected"] = True
        self.save()

    def import_cuts(self, core, attempts, target, limit=IMPORT_LIMIT):
        """Carry members' saved cuts into the core's labels, shortest first."""
        n, edges = core["vertices"], evidence.normalize_edges(core["edges"], core["vertices"])
        universe, pool = set(edges), {}
        for member, record in core["members"].items():
            inverse = {v: i for i, v in enumerate(record["map"])}
            for attempt in reversed(attempts(member)):
                log = attempt / solver.CUT_LOG
                if not log.is_file():
                    continue
                raw = log.read_bytes()
                for line in raw[:raw.rfind(b"\n") + 1].decode("utf-8").splitlines():
                    row = _relabel(json.loads(line), inverse, universe) if line.strip() else None
                    if row is not None:
                        pool.setdefault(solver.row_key(row), row)
                break
        size = lambda row: sum(map(len, evidence.obstruction_sides(row)))  # noqa: E731
        kept = 0
        with target.open("w", encoding="utf-8", newline="\n") as out:
            for row in sorted(pool.values(), key=size):
                if kept == limit:
                    break
                # A relabelled Kuratowski cut inside the core is still one. A contraction
                # or merge cut can also lean on an edge the core has lost.
                # The search checks every row again before using it.
                if isinstance(row, dict):
                    try:
                        evidence.check_cut(n, edges, row)
                    except ValueError:
                        continue
                out.write(json.dumps(row if isinstance(row, dict) else [list(e) for e in row],
                                     separators=(",", ":")) + "\n")
                kept += 1
        return kept


def _relabel(row, inverse, universe):
    """Translate a cut into core labels, or None if it uses something outside the core."""
    def move(edges):
        return [tuple(sorted((inverse[a], inverse[b]))) for a, b in edges]

    try:
        if isinstance(row, dict):
            moved = dict(row, first=move(row["first"]), second=move(row["second"]),
                         **{key: sorted(inverse[v] for v in row[key])
                            for key in ("clique", "branch", "core", "other") if key in row})
            if "zones" in row:
                moved["zones"] = [[sorted(inverse[v] for v in part) for part in zone] for zone in row["zones"]]
            used = moved["first"] + moved["second"]
        else:
            moved = used = move(row)
    except KeyError:
        return None
    if not universe.issuperset(used):
        return None
    if isinstance(row, dict):
        return dict(moved, first=sorted(map(list, moved["first"])), second=sorted(map(list, moved["second"])))
    return tuple(sorted(moved))
