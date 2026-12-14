#!/usr/bin/env python3
"""Conservative labelled graph intake for the static Earth–Moon screen (stdlib).

Usage: python repository_corpus.py --repo . --ref HEAD --audit audit.json > inputs.jsonl
A row is one labelled edge set plus all tracked origins. Use --all-graph-like to
include unlabelled graph-like records, or --include-decided to replay known cuts.
"""
import argparse
import base64
from collections import Counter
import gzip
import hashlib
import io
import json
import lzma
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import zlib

LIMIT = 48 * 1024 * 1024
FORMATS = re.compile(r"\.(?:jsonl?|gz|xz|b64|base64|b85|md|edges|g6|graph6)$", re.I)
EDGE_KEYS = ("target_edges", "full_edges", "exact_edges", "edges", "edge_list", "E", "graph", "target")
WORD_KEYS = (
    "ten", "ten_word", "tenword", "word10", "proper10", "coloring10",
    "colouring10", "ten_coloring", "ten_colouring", "ten_certificate",
    "colour10", "target_colouring10", "target_coloring10", "quotient_colour10",
    "abstract_colouring10", "word", "coloring", "colouring", "colors", "colours",
)
FENCE = chr(96) * 3
RE_FENCE = re.compile(r"^" + FENCE + r"([^\n]*)\n(.*?)^" + FENCE + r"[ \t]*$", re.M | re.S)
CAND_PATH = re.compile(r"target|candidate|control|open|unresolved|pending|frontier|odd-ring|mixed-nor|rerout|near|kernel", re.I)
OPEN = re.compile(r"\b(?:OPEN|UNKNOWN|UNRESOLVED|UNVERIFIED|NOT ESTABLISHED|TIMEOUT|INCONCLUSIVE|PENDING)\b", re.I)
CLOSED = re.compile(r"^(?:NOT BIPLANAR|NON BIPLANAR|NONBIPLANAR|CERTIFIED NON BIPLANAR)\b", re.I)
SPLIT = re.compile(r"^(?:SPLIT|BIPLANAR|CERTIFIED BIPLANAR|COMPLETE SPLIT)$", re.I)
STATES = ("status", "verdict", "geometry", "split_status", "geometry_status")
ORDER_KEYS = ("num_vertices", "n", "N", "order")
CAND_KEYS = {"target", "targets", "exact_target", "exact_targets", "open", "open_targets", "control", "controls"}
CLOSED_KEYS = {"closed", "closures", "excluded", "nonbiplanar"}
SKIP_PROOF = re.compile(r"(?:\.(?:drat|lrat|cnf|rup|log|txt|proof)\.(?:gz|xz)$|(?:^|/)(?:minor\.checkpoint|[^/]*\.lemmas|lemmas|[^/]*\.cuts)\.jsonl?(?:\.(?:gz|xz))?$)", re.I)
CUT_BRANCHES = {"planarity_cuts","nonplanar_cuts","cuts","cut_pool","kuratowski_cuts","witness_cuts","per_layer_cuts","signed_clauses","learnt_clauses"}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def tree(repo, ref):
    snap = git(repo, "rev-parse", f"{ref}^{{commit}}").decode().strip()
    out = []
    for entry in git(repo, "ls-tree", "-r", "-z", snap).split(b"\0"):
        if not entry:
            continue
        head, path = entry.split(b"\t", 1)
        mode, kind, sha = head.decode().split()
        path = path.decode("utf-8", "surrogateescape")
        if mode == "120000" or kind != "blob":
            continue
        if (not FORMATS.search(path) and not path.endswith("mission-008-real-donor-overlap/records.txt")) or SKIP_PROOF.search(path):
            continue
        # These higher-level directories hold code/docs rather than graph corpora,
        # but Markdown and JSON are still scanned. Skip only proof/CNF suffixes.
        out.append((path, sha))
    return snap, out


class Blobs:
    def __init__(self, repo, overlay=None):
        self.overlay = Path(overlay) if overlay else None
        self.p = subprocess.Popen(
            ["git", "-C", str(repo), "cat-file", "--batch"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            env=os.environ | {'GIT_NO_LAZY_FETCH': '1'},
        )

    def read(self, sha):
        if self.overlay is not None and (self.overlay/sha).is_file():
            blob = (self.overlay/sha).read_bytes()
            if len(blob) > LIMIT:
                raise ValueError('oversized overlay blob')
            content = f'blob {len(blob)}\0'.encode('ascii')+blob
            dig = hashlib.sha1(content) if len(sha)==40 else hashlib.sha256(content)
            if dig.hexdigest()!=sha:
                raise ValueError('overlay content does not match tracked Git blob hash')
            return blob
        q = self.p
        if q.poll() is not None:
            raise RuntimeError("git cat-file exited")
        q.stdin.write((sha + "\n").encode("ascii"))
        q.stdin.flush()
        h = q.stdout.readline().split()
        if len(h) != 3 or h[1] != b"blob":
            raise ValueError("tracked blob unavailable")
        size = int(h[2])
        if size > LIMIT:
            remaining = size
            while remaining:
                z = q.stdout.read(min(remaining, 2 ** 20))
                if not z:
                    raise EOFError("truncated oversized blob")
                remaining -= len(z)
            q.stdout.read(1)
            raise ValueError("tracked blob exceeds byte limit")
        blob = q.stdout.read(size)
        if len(blob) != size or q.stdout.read(1) != b"\n":
            raise EOFError("truncated git blob")
        return blob

    def __enter__(self):
        return self

    def __exit__(self, *_):
        if self.p.stdin:
            self.p.stdin.close()
        if self.p.stdout:
            self.p.stdout.close()
        self.p.wait()


def unpack(raw):
    if raw.startswith(b"\x1f\x8b"):
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as f:
            raw = f.read(LIMIT + 1)
    elif raw.startswith(b"\xfd7zXZ\0"):
        with lzma.LZMAFile(io.BytesIO(raw)) as f:
            raw = f.read(LIMIT + 1)
    elif len(raw) >= 2 and raw[0] == 0x78 and int.from_bytes(raw[:2], "big") % 31 == 0:
        dec = zlib.decompressobj()
        raw = dec.decompress(raw, LIMIT + 1)
        if dec.unconsumed_tail or not dec.eof:
            raise ValueError("truncated or oversized zlib packet")
    if len(raw) > LIMIT:
        raise ValueError("unpacked file exceeds byte limit")
    return raw


def packets(raw, encoded=None):
    """Unpack raw JSON/JSONL, gzip, xz, zlib, or base64/base85 compressed JSON."""
    if encoded is None and raw.lstrip(b"\xef\xbb\xbf \t\r\n")[:1] in (b"{", b"["):
        return [(0, raw)]
    if encoded is None and raw[:2] in (b"\x1f\x8b", b"\xfd7", b"x\x01", b"x\x9c", b"x\xda"):
        return [(0, unpack(raw))]
    modes = (encoded,) if encoded is not None else ("b64", "b85")
    out = []
    for mode in modes:
        parts = re.split(rb"\n(?=(?:H4sI|ABzY8))", raw.strip()) if mode in ("b64", "b85") else [raw]
        temp = []
        for j, part in enumerate(parts):
            packed = b"".join(part.split())
            if len(packed) < 8:
                continue
            if encoded is None:
                if mode == "b64" and not packed.startswith((b"H4sI", b"eJ", b"eN", b"/Td6")):
                    continue
                if mode == "b85" and not (packed.startswith(b"ABzY") or packed[:1] == b"c"):
                    continue
            try:
                dat = base64.b64decode(packed, validate=True) if mode == "b64" else base64.b85decode(packed)
                dat = unpack(dat)
            except (OSError, ValueError, EOFError, zlib.error, lzma.LZMAError):
                if encoded:
                    raise
                continue
            if dat.lstrip(b"\xef\xbb\xbf \t\r\n")[:1] in (b"{", b"["):
                temp.append((j, dat))
        out.extend(temp)
    return out


def as_json(raw, loc):
    raw = raw.strip()
    if not raw:
        return
    try:
        yield loc, json.loads(raw)
        return
    except (ValueError, UnicodeError):
        pass
    for i, row in enumerate(raw.splitlines(), 1):
        if row.strip():
            yield f"{loc}/line:{i}", json.loads(row)


def graph6(raw):
    raw = raw.strip()
    if raw.startswith(b">>graph6<<"):
        raw = raw[10:]
    v = [a - 63 for a in raw]
    if not v or not all(0 <= a < 64 for a in v):
        raise ValueError("invalid graph6")
    if v[0] != 63:
        n, k = v[0], 1
    elif len(v) >= 4 and v[1] != 63:
        n, k = (v[1] << 12) | (v[2] << 6) | v[3], 4
    elif len(v) >= 8:
        n, k = 0, 8
        for a in v[2:8]:
            n = (n << 6) | a
    else:
        raise ValueError("truncated graph6 order")
    needed = n * (n - 1) // 2
    if len(v) - k != (needed + 5) // 6:
        raise ValueError("wrong graph6 length")
    edges = []
    z = 0
    for b in range(n):
        for a in range(b):
            if v[k + z // 6] >> (5 - z % 6) & 1:
                edges.append((a, b))
            z += 1
    return {"n": n, "edges": edges}


def edgefile(raw):
    edges = []
    for w in raw.decode("utf-8-sig").splitlines():
        z = w.partition("#")[0].split()
        if z:
            if len(z) != 2:
                raise ValueError("expected two edge columns")
            edges.append(tuple(map(int, z)))
    return {"edges": edges}


def documents(path, raw, audit):
    if path.endswith(".md"):
        body = raw.decode("utf-8-sig").replace("\r\n", "\n")
        for i, m in enumerate(RE_FENCE.finditer(body), 1):
            lang, text = m.groups()
            if lang.strip().casefold() not in ("", "json", "jsonl", "text", "plain", "base85", "base64"):
                continue
            z = text.encode("utf-8")
            try:
                for j, data in packets(z):
                    yield from as_json(data, f"fence:{i}/packet:{j}")
            except (ValueError, UnicodeError, OSError, RecursionError, EOFError) as exc:
                audit["unreadable"].append({"path": path, "record": f"fence:{i}", "reason": str(exc)})
        return
    payload_path=path.removesuffix(".gz").removesuffix(".xz")
    if payload_path.endswith(".edges"):
        yield "$", edgefile(unpack(raw))
        return
    if payload_path.endswith((".g6", ".graph6")):
        for i, line in enumerate(unpack(raw).splitlines(), 1):
            if line.strip():
                yield f"line:{i}", graph6(line)
        return
    if path.endswith(".b85"):
        encoded = "b85"
    elif path.endswith((".b64", ".base64")):
        encoded = "b64"
    else:
        encoded = None
    if path.endswith((".gz", ".xz")):
        raw = unpack(raw)
    for j, data in packets(raw, encoded):
        yield from as_json(data, "$" if j == 0 else f"packet:{j}")


def walk(x, pointer, enclosing=(), parent=None):
    if isinstance(x, dict):
        yield x, pointer, enclosing, parent
        for k, v in x.items():
            if str(k).casefold() in CUT_BRANCHES:
                continue
            if isinstance(v, (dict, list)):
                k0 = str(k).replace("~", "~0").replace("/", "~1")
                yield from walk(v, pointer + "/" + k0, enclosing + (str(k).casefold(),), x)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, dict) or (isinstance(v, list) and v and isinstance(v[0], (list, dict))):
                yield from walk(v, pointer + "/" + str(i), enclosing, parent)
        if enclosing and enclosing[-1] in CAND_KEYS and x and all(
            isinstance(z, list) and len(z) == 2 and all(type(u) is int for u in z) for z in x
        ):
            yield {"edges": x}, pointer, enclosing, parent


def normalized(raw, n=None):
    pairs = set()
    if not isinstance(raw, (list, tuple)) or not raw:
        return None
    for z in raw:
        if not isinstance(z, (list, tuple)) or len(z) != 2:
            return None
        a, b = z
        if type(a) is not int or type(b) is not int or min(a, b) < 0 or a == b:
            return None
        if n is not None and max(a, b) >= n:
            return None
        pairs.add((min(a, b), max(a, b)))
    return pairs if len(pairs) == len(raw) else None


def pages_of(record, n):
    for a, b in (("edges_part1","edges_part2"),("E1","E2"),
                 ("page0","page1"),("layer0","layer1")):
        if a in record and b in record:
            p, q = record[a], record[b]
            break
    else:
        v = next((record[x] for x in ("pages","layers","partial_layers") if x in record), None)
        if not isinstance(v, list) or len(v) != 2:
            return None
        p, q = v
    p, q = (set() if p == [] else normalized(p, n)), (set() if q == [] else normalized(q, n))
    if p is None or q is None or p & q:
        return None
    return (p, q)


def one_rotation(n, E, R):
    if isinstance(R, dict):
        try:
            R = [R.get(str(i), R.get(i, [])) for i in range(n)]
        except (TypeError, ValueError):
            return False
    if not isinstance(R, list) or len(R) != n or not all(isinstance(z, list) for z in R):
        return False
    if any(type(v) is not int or not 0 <= v < n for x in R for v in x):
        return False
    darts = {(u, v) for u, z in enumerate(R) for v in z}
    if len(darts) != sum(map(len, R)) or darts != E | {(b, a) for a, b in E}:
        return False
    left = set(range(n))
    while left:
        r = min(left)
        Q = [r]
        C = {r}
        left.remove(r)
        for u in Q:
            for v in R[u]:
                if v in left:
                    Q.append(v)
                    C.add(v)
                    left.remove(v)
        if len(C) == 1:
            continue
        todo = {(u, v) for u in C for v in R[u]}
        m, faces = len(todo) // 2, 0
        while todo:
            start = min(todo)
            a, b = start
            while (a, b) in todo:
                todo.remove((a, b))
                a, b = b, R[b][(R[b].index(a) - 1) % len(R[b])]
            if (a, b) != start:
                return False
            faces += 1
        if len(C) - m + faces != 2:
            return False
    return True


def state(x):
    return re.sub(r"[-_]+", " ", x.strip()).upper() if isinstance(x, str) else ""


def extract(record, path, ctx, parent):
    raw = next((record[k] for k in EDGE_KEYS if k in record and isinstance(record[k], list)), None)
    n = next((record[k] for k in ORDER_KEYS if type(record.get(k)) is int), None)
    p = pages_of(record, n)
    E = normalized(raw,n) if raw is not None else (p[0]|p[1] if p else None)
    if not E:
        return
    if n is None:
        n = max(b for a,b in E)+1
    if n < 9:
        return
    q = [state(record.get(k)) for k in STATES]
    if parent and any(parent.get(k) is record for k in ("target", "exact_target", "reduced", "graph")):
        q += [state(parent.get(k)) for k in STATES]
    tag = set()
    if any(CLOSED.search(x) for x in q) or any(z in CLOSED_KEYS for z in ctx) and any(q):
        tag.add("reported_nonbiplanar")
    if any(SPLIT.search(x) for x in q):
        tag.add("reported_split")
    if any(OPEN.search(x) for x in q) or "open" in ctx or "open_targets" in ctx:
        tag.add("open")
    if "CONTROL" in q or "control" in ctx or "controls" in ctx:
        tag.add("control")
    if record.get("chi",record.get("chromatic_number")) == 10:
        tag.add("exact_ten_claim")
    if p is not None and p[0]|p[1] == E:
        R = next((record[k] for k in ("rot","rotations","rotation","embedding","faces_rotations") if k in record),None)
        if isinstance(R,list) and len(R)==2 and all(one_rotation(n,X,Y) for X,Y in zip(p,R)):
            tag.add("verified_full_split")
        else:
            tag.add("complete_edge_partition_not_verified")
    elif p is not None and (p[0] or p[1]) and (p[0]|p[1]) <= E:
        tag.add("partial_seed")
    for container in (record,parent or {}):
        if container is not record and not any(container.get(k) is record for k in
                                               ("target","exact_target","reduced","graph")):
            continue
        for k in WORD_KEYS:
            w = container.get(k)
            if isinstance(w,str) and w.isascii() and w.isdecimal():
                w = list(map(int,w))
            if (isinstance(w,list) and len(w)==n and all(type(c) is int for c in w) and
                  len(set(w))==10 and all(w[a]!=w[b] for a,b in E)):
                tag.add("proper_ten_word")
                break
    if CAND_PATH.search(PurePosixPath(path).name) or any(z in CAND_KEYS for z in ctx):
        tag.add("target_path")
    return n,sorted(E),tag


def graph_id(n,E):
    return hashlib.sha256(json.dumps([n,E],separators=(",",":")).encode()).hexdigest()


def curated_reconstructions(blobs, linked):
    """Literal reconstructible geometry variants used by the existing intake."""
    base = "research/ai-agent-b/"
    c = "research/ai-agent-c/"
    def raw(path):
        return blobs.read(linked[path])
    def jj(path):
        for loc,value in documents(path, raw(path), {"unreadable":[]}):
            return value
        raise ValueError("curated source not decoded: "+path)
    tet = base+"2026-12-07-draw-a-literal-tetrahedron-across-roomy-banks/roomy-real-K4-and-31-control.json.gz.b64"
    par = base+"2026-12-07-share-two-actual-private-sites-between-three-native-bodies/two-shared-sites.json.gz.b64"
    p0 = c+"mission-007-repaired-70-405/source.json"
    p1 = c+"mission-008-real-donor-overlap/records.txt"
    def row(label,n,edges,word,locations):
        norm=normalized(edges,n)
        if not norm or len(word)!=n or len(set(word))!=10 or any(word[u]==word[v] for u,v in norm):
            raise ValueError("curated labelled geometry variant no longer matches its ten-word: "+label)
        yield n,sorted(norm),[{"path":p,"record":r,"blob":linked[p],"name":label} for p,r in locations]
    if tet in linked:
        d=jj(tet)
        edges=d["peeled_source"]["edges"]
        if len(edges)!=368:raise ValueError("A-65-368 edge count changed")
        yield from row("A-65-368",65,edges,d["literal"]["target"]["colouring10"],
                       [(tet,"$/peeled_source")])
    if par in linked:
        original, physical, _ = jj(par)[0]
        target=original["target"]
        labels=target["homomorphism"].copy()
        if target["n"]!=54 or labels[53]!=28:
            raise ValueError("C-55-312 parent does not match")
        labels[53]=54
        keep={tuple(sorted((labels[u],labels[v]))) for u,v in physical["edges"]}
        minus={(0,11),(0,12),(5,12)};plus={(0,17),(0,18),(0,19),(0,20),(5,19),(5,20)}
        if not minus<=keep or plus&keep:
            raise ValueError("C-55-312 lift does not match")
        edges=sorted(keep-minus|plus)
        if len(edges)!=312:raise ValueError("C-55-312 edge count changed")
        yield from row("C-55-312",55,edges,target["colouring10"]+[7],[(par,"$/0/lift-to-55")])
    if p0 in linked and p1 in linked:
        target=jj(p0)["target"]
        E=normalized(target["edges"],70)
        T=[set(t["image"])-{t["image"][i] for i in t["ports"]}-set(t["guards"]) for t in target["tiles"]]
        for i,text in enumerate(raw(p1).decode("utf-8").splitlines(),1):
            w=text.split()
            if not w or w[0]!="L" or w[1] not in {"9","16","23"}:continue
            _,a,t,_,old,new,_,_,word=w
            old,new=int(old),int(new)
            delete={e for e in E if old in e and T[int(t)].intersection(e)}
            add={tuple(sorted((new,v if u==old else u))) for u,v in delete}
            edges=sorted(E-delete|add)
            if len(edges)!=405:raise ValueError("C-70-405 overlap edge count changed")
            yield from row("C-70-405-overlap-"+a,70,edges,list(map(int,word)),[(p0,"$/target"),(p1,"line:"+str(i))])




def repository_corpus(repo, ref="HEAD", *, all_graph_like=False, include_decided=False, audit=None, overlay=None, shard=0, shards=1):
    """Return iterator of dictionaries with n, edges, label, id, origins, and tags."""
    audit = {} if audit is None else audit
    snap, files = tree(repo,ref)
    files_all=files
    files=files[shard::shards]
    counts = Counter(files_considered=len(files))
    audit.update(commit=snap, unreadable=[], counts=counts, mode=("all_graph_like" if all_graph_like else "target_signals"), shard=shard, shards=shards, total_tracked_blob_rows=len(files_all))
    G = {}
    output = []
    with Blobs(repo, overlay) as blobs:
        try:
            for n,E,origins in (curated_reconstructions(blobs, dict(files_all)) if shard==0 else []):
                item=G.setdefault(graph_id(n,E),[n,json.dumps(E,separators=(",",":")),set(),[]]);item[2].add("open");item[3].extend(origins)
                counts["curated_reconstructions"] += 1
        except (OSError, ValueError, EOFError, KeyError, IndexError, RuntimeError) as exc:
            audit["unreadable"].append({"path":"curated-reconstructions", "reason":str(exc)})
        for idx,(path,sha) in enumerate(files,1):
            if path.endswith((".tar.gz",".tar.xz",".lem.gz",".py.gz",".cpp.gz",".hpp.gz")):
                counts["preclassified_archive_or_source"] += 1
                continue
            # S045 closeout independently checked all 642,381 candidate
            # records as planar and nine-coloured. They are not open targets.
            if path.startswith("validation/S045/") and (
                path.endswith("/CANDIDATES.jsonl.gz") or "/journals/" in path
            ):
                counts["s045_already_drawn_archive"] += 1
                continue
            if idx % 200 == 0 and os.environ.get('EM_CORPUS_PROGRESS'):
                print(idx, len(files), path, len(G), file=sys.stderr, flush=True)
            try:
                raw = blobs.read(sha)
                counts["files_read"] += 1
                for loc,value in documents(path, raw, audit):
                    counts["documents_decoded"] += 1
                    for record,ptr,ctx,parent in walk(value,loc):
                        hit = extract(record,path,ctx,parent)
                        if not hit:
                            continue
                        n,E,tags = hit
                        counts["graph_records"] += 1
                        ident = graph_id(n,E)
                        info = G.setdefault(ident, [n,json.dumps(E,separators=(",",":")),set(),[]])
                        info[2].update(tags)
                        info[3].append({"path":path,"record":ptr,"blob":sha})
            except (OSError, ValueError, EOFError, UnicodeError, RecursionError, RuntimeError,
                    zlib.error, lzma.LZMAError) as exc:
                audit["unreadable"].append({"path":path,"blob":sha,"reason":str(exc)})
    counts["distinct_labelled_graphs"] = len(G)
    counts["unreadable"] = len(audit["unreadable"])
    decision = {"verified_full_split","reported_nonbiplanar","reported_split"}
    signals = {"open","control","proper_ten_word","exact_ten_claim","target_path"}
    for ident,(n,E,tags,origins) in G.items():
        if tags & decision:
            counts["decided_or_reported_decided"] += 1
            if not include_decided:
                continue
        if not tags & signals and not all_graph_like:
            counts["without_target_signal"] += 1
            continue
        main = next((o for o in origins if CAND_PATH.search(PurePosixPath(o["path"]).name)), origins[0])
        output.append({"id":ident,"n":n,"edges":E,"label":main["path"]+":"+main["record"],
                       "origins":origins,"tags":sorted(tags)})
    output.sort(key=lambda z:("open" not in z["tags"],"control" not in z["tags"],z["n"],z["label"]))
    counts["output"] = len(output)
    for row in output:
        row["edges"]=json.loads(row["edges"])
        yield row


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo",type=Path,default=Path.cwd())
    ap.add_argument("--ref",default="HEAD")
    ap.add_argument("--audit",type=Path)
    ap.add_argument("--overlay",type=Path,help="directory of exact raw blobs named by their Git object hashes")
    ap.add_argument("--all-graph-like",action="store_true")
    ap.add_argument("--include-decided",action="store_true")
    ap.add_argument("--shard",type=int,default=0)
    ap.add_argument("--shards",type=int,default=1)
    a=ap.parse_args()
    if not 0 <= a.shard < a.shards:
        ap.error("need 0 <= shard < shards")
    audit={}
    for row in repository_corpus(a.repo,a.ref,all_graph_like=a.all_graph_like,
                                 include_decided=a.include_decided,audit=audit,overlay=a.overlay,shard=a.shard,shards=a.shards):
        print(json.dumps(row,ensure_ascii=True,separators=(",",":")))
    if a.audit:
        a.audit.write_text(json.dumps(audit,indent=2)+"\n")
    else:
        print(json.dumps({k:v for k,v in audit.items() if k!="unreadable"}),file=sys.stderr)


if __name__=="__main__":
    main()

