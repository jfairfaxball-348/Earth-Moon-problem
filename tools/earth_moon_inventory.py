"""Discover labelled lower-bound targets in tracked research records."""

import base64
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
import io
from itertools import combinations, islice
import json
from pathlib import Path
import re
import subprocess
import sys
import warnings

import networkx as nx

if __package__:
    from . import earth_moon_certificate as evidence, earth_moon_frontier as frontier
    from .blowup_graph import blowup
    from .earth_moon_cores import isomorphism
else:
    import earth_moon_certificate as evidence
    import earth_moon_frontier as frontier
    from blowup_graph import blowup
    from earth_moon_cores import isomorphism

ROOT = frontier.ROOT
STRUCTURAL = "validation/lower-bound/solver-verdicts/structural.json"
# Archives of labelled graphs with a geometric proof, under validation/lower-bound:
# the command that replays them, then the files it covers.
PROOF_ARCHIVES = (
    ("2026-12-11-frontier-links/verify_links.py", (), ("obstructions.jsonl.gz", "exterior-folds.jsonl.gz")),
    ("2026-12-11-frontier-links/verify_contacts.py", (), ("contacts.jsonl.gz",)),
    ("2026-12-11-frontier-links/verify_projected.py", (), ("projected.jsonl.gz",)),
    ("2026-12-11-frontier-links/verify_components.py", (), ("component-inputs.json.gz",)),
    ("forced-pair-screen/verify_sweep.py", ("agent-a-priority-proofs.jsonl.gz.b64",),
     ("agent-a-priority-proofs.jsonl.gz.b64",)),
    ("forced-pair-screen/verify_sweep.py", ("snapshot-positive-proofs.jsonl.gz.b64",),
     ("snapshot-positive-proofs.jsonl.gz.b64",)),
    ("solver-verdicts/prescreen.py", ("verify",), ("prescreen.jsonl.gz",)),
)
MAX_RECORD_BYTES = 24 * 1024 * 1024
WORD_KEYS = (
    "ten", "ten_word", "tenword", "word10", "proper10", "coloring10", "colouring10",
    "ten_coloring", "ten_colouring", "ten_certificate", "colour10", "target_colouring10",
    "target_coloring10", "quotient_colour10", "abstract_colouring10", "word", "coloring",
    "colouring", "colors", "colours",
)
EDGE_KEYS = ("target_edges", "full_edges", "exact_edges", "edges", "E", "graph", "target")
OPEN = re.compile(r"\b(?:unknown|unresolved|unverified|not established|remains open)\b", re.I)
CLOSED = re.compile(r"^(?:not[_ -]biplanar|non[_ -]?biplanar|not biplanar|"
                    r"certified[_ -]non[_ -]?biplanar)(?:\b|_)", re.I)
FENCES = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)
# How a gzip stream starts in each text encoding, and how to undo that encoding.
PACKETS = {"H4sI": lambda text: base64.b64decode(text, validate=True), "ABzY8": base64.b85decode}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8")


def graph_id(n, edges):
    payload = json.dumps([n, edges], separators=(",", ":")).encode("ascii")
    return sha256(payload).hexdigest()


def records(value, location, parent=None):
    if isinstance(value, dict):
        yield value, location, parent
        for key, child in value.items():
            if isinstance(child, (dict, list)):
                yield from records(child, f"{location}/{key}", value)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            if isinstance(child, dict) or (isinstance(child, list) and child and
                                           isinstance(child[0], (dict, list))):
                yield from records(child, f"{location}/{index}", parent)


def unpack(raw):
    if raw.startswith(b"\x1f\x8b"):
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as archive:
            prefix = archive.read(2048)
            if prefix.lstrip()[:1] not in (b"{", b"["):
                return None
            raw = prefix + archive.read(MAX_RECORD_BYTES + 1 - len(prefix))
    if len(raw) > MAX_RECORD_BYTES:
        raise ValueError("decoded record exceeds the intake limit")
    if raw.lstrip(b"\xef\xbb\xbf \r\n\t")[:1] in (b"{", b"["):
        try:
            return json.loads(raw)
        except json.JSONDecodeError as exc:
            if exc.msg != "Extra data":
                raise
            return [json.loads(row) for row in raw.splitlines() if row.strip()]
    return None


def read_records(path):
    if path.stat().st_size > MAX_RECORD_BYTES:
        raise ValueError("record exceeds the intake limit")
    raw = path.read_bytes()
    if path.suffix.lower() == ".md":
        body = raw.decode("utf-8-sig").replace("\r\n", "\n")
        for i, match in enumerate(FENCES.finditer(body), 1):
            language, block = match.groups()
            contents = block.strip()
            start = "".join(contents[:64].split())
            magic = next((prefix for prefix in PACKETS if start.startswith(prefix)), None)
            if language.strip() in {"json", "jsonl", "text", ""} and contents.startswith(("{", "[")):
                try:
                    yield f"fence {i}", json.loads(contents)
                except ValueError:
                    if language.strip() == "jsonl":
                        for j, row in enumerate(contents.splitlines(), 1):
                            yield f"fence {i}/line {j}", json.loads(row)
            elif magic:
                chunks = re.split(rf"\n\s*(?={magic})", contents)
                for j, chunk in enumerate(chunks, 1):
                    location = f"fence {i}" if len(chunks) == 1 else f"fence {i}/packet {j}"
                    try:
                        value = unpack(PACKETS[magic]("".join(chunk.split())))
                    except (OSError, ValueError, EOFError) as exc:
                        yield location, {"_read_failure": str(exc)}
                        continue
                    if value is not None:
                        yield location, value
    else:
        if path.suffix.lower() in {".b64", ".base64"}:
            raw = base64.b64decode(b"".join(raw.split()), validate=True)
        elif path.suffix.lower() == ".b85":
            raw = base64.b85decode(b"".join(raw.split()))
        if path.suffix == ".jsonl":
            for line, row in enumerate(raw.splitlines(), 1):
                if row.strip():
                    yield f"line {line}", json.loads(row)
        else:
            value = unpack(raw)
            if value is not None:
                yield "$", value


def normalize_word(raw):
    if isinstance(raw, str):
        if raw.isascii() and raw.isdecimal():
            raw = list(map(int, raw))
        else:
            return None
    if not isinstance(raw, list) or any(type(c) is not int for c in raw):
        return None
    colors = {c: i for i, c in enumerate(sorted(set(raw)))}
    if not 1 <= len(colors) <= 10:
        return None
    return [colors[c] for c in raw]


def nine_colouring(n, edges, *holders):
    """A proper colouring of this graph with at most nine colours found in a record, or None.

    A record of a ten-colour target can also carry a nine-colouring, under any name.
    Every field, and every entry of a list of words, is tested against the graph itself.
    """
    for holder in holders:
        for value in holder.values():
            rows = value if isinstance(value, list) and value and isinstance(value[0], (list, str)) else [value]
            for row in rows:
                if not isinstance(row, (list, str)) or len(row) != n:
                    continue
                word = normalize_word(row)
                try:
                    if word is not None and evidence.check_colouring(n, edges, word, 9) <= 9:
                        return word
                except ValueError:
                    continue
    return None


def get_parts(record, parent, n, edges):
    for container in (record, parent or {}):
        parts = container.get("partial_layers", container.get("pages"))
        if parts is None and {"edges_part1", "edges_part2"} <= container.keys():
            parts = [container["edges_part1"], container["edges_part2"]]
        if parts is None:
            parts = container.get("layers")
        if not isinstance(parts, list) or len(parts) != 2:
            continue
        try:
            left, right = (evidence.normalize_edges(part, n) for part in parts)
            union = evidence.normalize_edges(left + right, n)
        except ValueError:
            continue
        if not union or not set(edges).issuperset(union):
            continue
        if container is not record:
            # A larger physical lift can happen to use some smaller labels.
            # Only take parent pages explicitly on this same vertex set.
            parent_n = container.get("n", container.get("num_vertices"))
            if parent_n != n:
                continue
        if all(nx.check_planarity(nx.Graph(part))[0] for part in (left, right)):
            if union == edges:
                return {"edges_part1": left, "edges_part2": right}
            return {"partial_layers": [left, right]}
    return {}


def extract(record, parent):
    raw = next((record[key] for key in EDGE_KEYS if isinstance(record.get(key), list)), None)
    if raw is None and {"edges_part1", "edges_part2"} <= record.keys():
        a, b = record["edges_part1"], record["edges_part2"]
        if isinstance(a, list) and isinstance(b, list):
            raw = a + b
    if raw is None:
        parts = record.get("layers")
        if isinstance(parts, list) and len(parts) == 2 and all(isinstance(row, list) for row in parts):
            raw = parts[0] + parts[1]
    if not isinstance(raw, list) or len(raw) < 45:
        return None
    status = " ".join(str(record.get(key, "")) for key in ("status", "verdict", "geometry"))
    known_open = record.get("status") == "OPEN" or bool(OPEN.search(status.replace("_", " ")))
    known_closed = any(
        CLOSED.search(str(record.get(key, ""))) for key in ("status", "verdict", "geometry"))
    words = [normalize_word(record.get(key)) for key in WORD_KEYS if key in record]
    if not words and parent and any(parent.get(key) is record for key in ("target", "exact_target", "reduced")):
        words = [normalize_word(parent.get(key)) for key in WORD_KEYS if key in parent]
    explicit = record.get("chromatic_number", record.get("chi")) == 10
    if not (any(word and len(set(word)) == 10 for word in words) or explicit or known_open or known_closed):
        return None
    try:
        edges = evidence.normalize_edges(raw)
        bound = max(v for _, v in edges) + 1
        n = record.get("num_vertices", record.get("n", record.get("N")))
        if type(n) is not int:
            n = max([bound, *(len(word) for word in words if word)])
        if n < bound:
            return None
    except ValueError:
        return None
    colours = []
    for word in words:
        try:
            if word is not None:
                colours.append((evidence.check_colouring(n, edges, word, 10), word))
        except ValueError:
            continue
    if not colours and not (explicit or known_open or known_closed):
        return None
    data = {"num_vertices": n, "edges": edges}
    nine = nine_colouring(n, edges, record, parent or {})
    if nine is not None:
        return dict(data, coloring=nine), "nine-colouring in graph record"
    if colours:
        data["coloring"] = min(colours)[1]
    if known_closed:
        return data, "nonbiplanar in graph record"
    data.update(get_parts(record, parent, n, edges))
    return data, "documented open" if known_open else None


def archived_proofs():
    """Yield the graphs of each geometric proof archive, once its own checker accepts it."""
    for checker, arguments, archives in PROOF_ARCHIVES:
        script = ROOT / "validation/lower-bound" / checker
        if not all(script.with_name(name).is_file() for name in archives):
            continue
        command = [sys.executable, "-S", script.name, *arguments]
        replay = subprocess.run(command, cwd=script.parent, capture_output=True, text=True)
        if replay.returncode:
            raise ValueError(f"{checker} rejects its archive: {replay.stderr.strip()[-300:]}")
        for name in archives:
            body = script.with_name(name).read_bytes()
            if name.endswith(".b64"):
                body = base64.b64decode(b"".join(body.split()), validate=True)
            body = gzip.decompress(body).decode("ascii")
            for row in json.loads(body) if name.endswith(".json.gz") else map(json.loads, body.splitlines()):
                n, edges = (row["n"], row["edges"]) if "n" in row and "edges" in row and isinstance(
                    row["edges"], list) else (row["input_n"], row["input_edges"])
                screen = row.get("method") or row.get("certificate", {}).get("rule")
                yield n, edges, f"validation/lower-bound/{checker} {name}" + (f" [{screen}]" if screen else "")


def known_exclusions():
    """Import scoped decisions only where we can bind them to literal edges."""
    exclusions = {}

    def add(n, raw, source):
        edges = evidence.normalize_edges(raw, n)
        exclusions[graph_id(n, edges)] = ({"num_vertices": n, "edges": edges}, source)

    source = "validation/S025/TRANSFER_271.json"
    transfer = evidence.read_json(ROOT / source)
    original = evidence.read_json(ROOT / "validation/S003/survivors_alpha_ge3.json")
    if len(original) != 271 or len(transfer["rows"]) != len(original):
        raise ValueError("original frontier and closure record disagree")
    for (g6, weights, *_), row in zip(original, transfer["rows"], strict=True):
        edges, _ = blowup(g6, weights)
        if (row["graph6"], row["weights"], row["n"], row["m"]) != (g6, weights, sum(weights), len(edges)):
            raise ValueError("original frontier graph does not match its closure record")
        add(sum(weights), edges, source)
    for path in sorted((ROOT / "research/ai-agent-c/mission-010-convergence-construction"
                        / "certificates").glob("*/*.edges")):
        if path.with_name("proof.drat.gz").is_file():
            n, edges, _ = evidence.read_graph(path)
            add(n, edges, path.with_name("proof.drat.gz").relative_to(ROOT).as_posix())

    b = "research/ai-agent-b/"
    closed = [
        (b + "2026-12-05-open-trim-exchange-frontier/two-edge-trim.json",
         b + "2026-12-06-trim-geometry-closure/README.md"),
        (b + "2026-12-05-open-trim-exchange-frontier/marked-exchange.json",
         b + "2026-12-05-marked-exchange-closure/README.md"),
    ]
    archive = ROOT / b / "2026-12-05-marked-exchange-closure/evidence.json.gz"
    exact = unpack(archive.read_bytes())["graph"]
    old = evidence.read_json(ROOT / closed[1][0])
    if evidence.normalize_edges(old["edges"]) != evidence.normalize_edges(exact["edges"]):
        closed.pop()
    add(exact["n"], exact["edges"], archive.relative_to(ROOT).as_posix())
    for name, note in closed:
        target = evidence.read_json(ROOT / name)
        add(target["n"], target["edges"], note)
    weighted = b + "2026-12-08-put-the-unit-weight-on-one-real-seat/weighted-targets.json"
    for row in evidence.read_json(ROOT / weighted):
        target = row["exact_target"]
        add(target["n"], target["edges"], "research/AI_AGENT_A_SEARCH_LOG.md:52552")
    for size in ("34-187", "44-249", "44-252", "64-367"):
        path = f"research/shared/2026-12-07-sparse-donor-residual-transversals/residual-target-{size}.json"
        target = evidence.read_json(ROOT / path)
        add(target["n"], target["edges"], "research/shared/2026-12-07-residual-path-extraction/README.md")
    # Graphs closed by a replayed structural proof instead of a solver run.
    for row in evidence.read_json(ROOT / STRUCTURAL):
        n, edges, _ = evidence.read_graph(ROOT / row["graph"])
        if graph_id(n, edges) != row["labelled_sha256"]:
            raise ValueError(f"structural verdict does not match its graph: {row['graph']}")
        add(n, edges, row["proof_text"])
    for row in archived_proofs():
        add(*row)
    return exclusions


def quick_screen(data, graph):
    n, edges = data["num_vertices"], data["edges"]
    if detail := evidence.density_obstruction(n, edges):
        return "Euler edge count", detail
    neighbors = evidence.adjacency(n, edges)
    core, _ = evidence.peel(neighbors, 7)
    if len(core) < n and len(core) >= 3:
        subgraph = graph.subgraph(core)
        if subgraph.number_of_edges() > 6 * len(core) - 12:
            return "induced Euler edge count", {"vertices": core, "edges": subgraph.number_of_edges()}
    for clique in islice(nx.find_cliques(nx.k_core(graph, k=7)), 512):
        if len(clique) >= 9:
            return "literal K9", sorted(clique[:9])
        for base in combinations(clique, 7):
            common = set.intersection(*(neighbors[v] for v in base))
            if len(common) >= 3:
                return "literal K7 joined to three vertices", [sorted(base), sorted(common)[:3]]
    coloring = nx.coloring.greedy_color(graph, strategy="DSATUR")
    if len(set(coloring.values())) <= 9:
        return "proper <=9 colouring", [coloring[v] for v in range(n)]
    return None, None


def documented_repairs():
    """Recover the three exact overlap targets named in C's current-best record."""
    parent = "research/ai-agent-c/mission-007-repaired-70-405/source.json"
    source = "research/ai-agent-c/mission-008-real-donor-overlap/records.txt"
    original = evidence.read_json(ROOT / parent)["target"]
    edges = set(evidence.normalize_edges(original["edges"], 70))
    interiors = [set(tile["image"]) - {tile["image"][i] for i in tile["ports"]}
                 - set(tile["guards"]) for tile in original["tiles"]]
    for line, record in enumerate((ROOT / source).read_text(encoding="utf-8").splitlines(), 1):
        fields = record.split()
        if not fields or fields[0] != "L" or fields[1] not in {"9", "16", "23"}:
            continue
        _, _, tile, _, old, new, _, _, raw = fields
        private = interiors[int(tile)]
        old, new = int(old), int(new)
        moved = {edge for edge in edges if old in edge and private.intersection(edge)}
        rewritten = {tuple(sorted((new, v if u == old else u))) for u, v in moved}
        target = evidence.normalize_edges(list((edges - moved) | rewritten), 70)
        word = normalize_word(raw)
        if len(target) != 405 or evidence.check_colouring(70, target, word, 10) != 10:
            raise ValueError(f"C overlap record {fields[1]} does not match its target")
        yield {"num_vertices": 70, "edges": target, "coloring": word}, source, f"line {line}"


def fingerprint(n, edges):
    """The graph and its Weisfeiler-Lehman bucket.

    Isomorphic graphs share a bucket, but only an exact isomorphism check may merge two.
    """
    graph = nx.Graph(edges)
    graph.add_nodes_from(range(n))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        return graph, (len(graph), len(edges), nx.weisfeiler_lehman_graph_hash(graph))


def coverage():
    roots = ("candidates", "lower-bound", "research", "validation")
    files = git("ls-files", "-z", "--", *roots).split("\0")
    exclusions = known_exclusions()
    inbox, decisions, unreadable = {}, {}, []
    counters = Counter()
    primary = set()

    def add(data, status, source, selector, name=None):
        key = graph_id(data["num_vertices"], data["edges"])
        origin = {"path": source, "record": selector, "labelled_sha256": key}
        if name is not None:
            origin["name"] = name
            primary.add(key)
        score = sum(len(row) for row in data.get("partial_layers", []))
        if "edges_part1" in data:
            score = len(data["edges"]) + 1
        item = inbox.setdefault(key, {"data": data, "origins": [], "score": score,
                                     "documented_open": False})
        item["origins"].append(origin)
        item["documented_open"] |= status == "documented open"
        if (score, "coloring" in data) > (item["score"], "coloring" in item["data"]):
            item.update(data=data, score=score)
        if status not in ("documented open", None):
            decisions[key] = {"reason": status, "source": origin}
            if status == "nine-colouring in graph record":
                decisions[key]["evidence"] = data["coloring"]

    for name in frontier.FRONTIER:
        candidate = frontier.load_candidate(name)
        add(candidate, "documented open", candidate["provenance"]["source"], "curated", name)
    for data, source, selector in documented_repairs():
        add(data, "documented open", source, selector)
    for data, source in exclusions.values():
        add(data, "archived literal exclusion", source, "archived decision")
    for filename in filter(None, files):
        path = ROOT / filename
        if path.suffix.lower() not in {".json", ".jsonl", ".gz", ".b64", ".base64", ".b85", ".md"}:
            continue
        if path.name.endswith((".drat.gz", ".cnf.gz", ".lrat.gz", "lemmas.json.gz")):
            continue
        counters["files_considered"] += 1
        try:
            for location, value in read_records(path):
                if isinstance(value, dict) and "_read_failure" in value:
                    unreadable.append({"path": filename, "record": location,
                                       "reason": value["_read_failure"]})
                    continue
                counters["decoded_documents"] += 1
                for record, selector, parent in records(value, location):
                    candidate = extract(record, parent)
                    if candidate is not None:
                        counters["graph_records"] += 1
                        add(*candidate, filename, selector)
        except (OSError, ValueError, EOFError, RecursionError) as exc:
            unreadable.append({"path": filename, "reason": str(exc)})

    # Include already decided records so label aliases inherit them.
    groups = defaultdict(list)
    queued = []
    for key, item in sorted(inbox.items(), key=lambda row: (row[0] not in exclusions and row[0] not in decisions,
                                                            row[0] not in primary, -row[1]["score"], row[0])):
        data = item["data"]
        graph, bucket = fingerprint(data["num_vertices"], data["edges"])
        reason = decisions.get(key)
        if key in exclusions:
            reason = {"reason": "archived literal exclusion", "source": exclusions[key][1]}
        matched = next(((old, g) for old, g in groups[bucket] if isomorphism(graph, g) is not None), None)
        if matched is not None:
            old, _ = matched
            old["origins"].extend(item["origins"])
            old["documented_open"] |= item["documented_open"]
            counters["isomorphic_duplicates"] += 1
            continue
        if reason is None:
            label, witness = quick_screen(data, graph)
            if label:
                reason = {"reason": label, "evidence": witness}
        item.update(id=key, disposition=reason)
        groups[bucket].append((item, graph))
        if reason is None:
            queued.append(item)
        else:
            counters[reason["reason"]] += 1
    queued.sort(key=lambda row: (not row["documented_open"],
                                 not any("name" in origin for origin in row["origins"]),
                                 "coloring" not in row["data"],
                                 (len(row["data"]["edges"]) - row["score"]) if row["score"] else 400,
                                 row["data"]["num_vertices"], row["id"]))
    rejected = [dict(id=row["id"], origins=row["origins"], **row["disposition"])
                for group in groups.values() for row, _ in group if row["disposition"] is not None]
    audit = {"snapshot": git("rev-parse", "HEAD").strip(), "counts": dict(counters),
             "skipped_or_unreadable_files": unreadable, "excluded": rejected}
    return queued, audit
