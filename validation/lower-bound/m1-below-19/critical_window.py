"""Exhaustive search for k-critical graphs on n vertices with emin..emax edges.

Used for the non-Ore windows of the M1 theorem (README.md). Every k-critical graph F
on n vertices other than K_k satisfies: min degree >= k-1, no K_k, not (k-1)-colourable.
The search enumerates labelled graphs with those properties and emin <= e <= emax, up to
the symmetry break of Codish, Miller, Prosser and Stuckey (for rows i < j, row i <=lex row j
with columns i and j omitted), which keeps a representative of every isomorphism class.

Cuts (each keeps every k-critical graph with the stated order and size):
  - balanced cuts, added up front: for every partition of the vertices into k-1 classes of
    the most even sizes, some edge lies inside a class;
  - colouring cuts, lazily: the same clause for a (k-1)-colouring of the current candidate;
  - subgraph cuts: when the candidate is not (k-1)-colourable, an edge-minimal
    non-(k-1)-colourable subgraph F' is found greedily. A graph containing F' is F' itself
    or not k-critical, so "not every edge of F'" is added. F' is recorded first if it has
    n vertices and emin..emax edges.
UNSAT therefore means every k-critical graph of the window has been recorded (up to
isomorphism, possibly with repeats).

Optional sixth argument "gallai": also use Gallai's theorem that in a k-critical graph the
vertices of degree k-1 induce a Gallai forest (every block complete or an odd cycle).
The search then forbids an induced 4-cycle or an induced K4 - e on four such vertices.

usage: critical_window.py N K EMIN EMAX SECONDS OUT_JSON [gallai]
"""
import itertools, json, sys, threading, time
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType

N, K, EMIN, EMAX = (int(a) for a in sys.argv[1:5])
budget, out_path = float(sys.argv[5]), sys.argv[6]
GALLAI = len(sys.argv) > 7 and sys.argv[7] == "gallai"
C = K - 1  # colours of the cuts
pairs = list(itertools.combinations(range(N), 2))
var = {p: i + 1 for i, p in enumerate(pairs)}
x = lambda u, v: var[(u, v) if u < v else (v, u)]
top = len(pairs)
clauses = []


def add_card(enc):
    global top
    top = max(top, enc.nv)
    clauses.extend(enc.clauses)


for v in range(N):
    add_card(CardEnc.atleast([x(v, w) for w in range(N) if w != v], bound=K - 1, top_id=top, encoding=EncType.seqcounter))
allv = [var[p] for p in pairs]
add_card(CardEnc.atmost(allv, bound=EMAX, top_id=top, encoding=EncType.totalizer))
add_card(CardEnc.atleast(allv, bound=EMIN, top_id=top, encoding=EncType.totalizer))
if GALLAI:
    low = {}
    for v in range(N):
        lits = [x(v, w) for w in range(N) if w != v]
        top += 1; low[v] = top
        enc = CardEnc.atmost(lits, bound=K - 1, top_id=top, encoding=EncType.seqcounter)
        top = max(top, enc.nv); clauses.extend([[-low[v]] + c for c in enc.clauses])
        enc = CardEnc.atleast(lits, bound=K, top_id=top, encoding=EncType.seqcounter)
        top = max(top, enc.nv); clauses.extend([[low[v]] + c for c in enc.clauses])
    for Q in itertools.combinations(range(N), 4):
        lowc = [-low[v] for v in Q]
        qp = list(itertools.combinations(Q, 2))
        for miss in qp:  # induced K4 - e
            clauses.append(lowc + [-x(*e) for e in qp if e != miss] + [x(*miss)])
        a, b, c, d = Q
        for cyc in ((a, b, c, d), (a, b, d, c), (a, c, b, d)):  # induced 4-cycles
            ce = [(cyc[i], cyc[(i + 1) % 4]) for i in range(4)]
            ch = [(cyc[0], cyc[2]), (cyc[1], cyc[3])]
            clauses.append(lowc + [-x(*e) for e in ce] + [x(*e) for e in ch])
for S in itertools.combinations(range(N), K):
    clauses.append([-x(u, v) for u, v in itertools.combinations(S, 2)])
for i in range(N):
    for j in range(i + 1, N):
        prev = None
        for k in (k for k in range(N) if k not in (i, j)):
            a, b = x(i, k), x(j, k)
            pre = [] if prev is None else [-prev]
            clauses.append(pre + [-a, b])
            top += 1
            clauses.append(pre + [-a, -b, top])
            clauses.append(pre + [a, b, top])
            prev = top


def partitions(vs, sizes):
    """Each set partition of vs into blocks whose sizes are the multiset `sizes`, once:
    the block of the smallest remaining vertex is chosen first, with any remaining size."""
    if not vs:
        if not sizes:
            yield []
        return
    first = vs[0]
    for s0 in sorted(set(sizes)):
        rest_sizes = list(sizes); rest_sizes.remove(s0)
        for others in itertools.combinations(vs[1:], s0 - 1):
            block = (first,) + others
            remaining = [v for v in vs if v not in block]
            for p in partitions(remaining, rest_sizes):
                yield [block] + p


S = Glucose4(bootstrap_with=clauses)
del clauses
q, r = divmod(N, C)
sizes = [q + 1] * r + [q] * (C - r)
nbal = 0
for P in partitions(list(range(N)), sizes):
    S.add_clause([x(u, v) for B in P for u, v in itertools.combinations(B, 2)])
    nbal += 1
print(f"n={N} k={K} edges {EMIN}..{EMAX}: {nbal} balanced partition cuts of sizes {sizes}", flush=True)


def colouring(E):
    s = Glucose4()
    c = lambda v, i: v * C + i + 1
    for v in range(N):
        s.add_clause([c(v, i) for i in range(C)])
    for u, v in E:
        for i in range(C):
            s.add_clause([-c(u, i), -c(v, i)])
    s.add_clause([c(0, 0)])
    ok = s.solve()
    m = set(l for l in s.get_model() if l > 0) if ok else None
    s.delete()
    return None if m is None else [next(i for i in range(C) if c(v, i) in m) for v in range(N)]


t0 = last = time.time(); it = ncol = nsub = 0
found, kinds, status = [], {}, "TIMEOUT"
sidecar = open(out_path + ".found.jsonl", "w")  # window graphs as they are found
timer = threading.Timer(budget, S.interrupt); timer.daemon = True; timer.start()
while time.time() - t0 < budget:
    r = S.solve_limited(expect_interrupt=True)
    if r is None:
        break  # deadline
    if not r:
        status = "UNSAT"; break
    it += 1
    m = set(l for l in S.get_model() if 0 < l <= len(pairs))
    E = [p for p in pairs if var[p] in m]
    col = colouring(E)
    if col is not None:
        S.add_clause([x(u, v) for u, v in pairs if col[u] == col[v]]); ncol += 1
        continue
    Fp = list(E)
    for e in list(Fp):
        trial = [f for f in Fp if f != e]
        if colouring(trial) is None:
            Fp = trial
    nv = len({v for e in Fp for v in e})
    kinds[f"{nv}v/{len(Fp)}e"] = kinds.get(f"{nv}v/{len(Fp)}e", 0) + 1
    if nv == N and EMIN <= len(Fp) <= EMAX:
        found.append(sorted(Fp))
        sidecar.write(json.dumps(sorted(Fp)) + "\n"); sidecar.flush()
    S.add_clause([-x(u, v) for u, v in Fp]); nsub += 1
    if time.time() - last > 60:
        last = time.time()
        print(f"{last - t0:7.0f}s it={it} colour cuts={ncol} subgraph cuts={nsub} {kinds} found={len(found)}", flush=True)
timer.cancel()
res = dict(n=N, k=K, emin=EMIN, emax=EMAX, gallai=GALLAI, status=status, seconds=round(time.time() - t0, 1), iterations=it,
           balanced_cuts=nbal, colour_cuts=ncol, subgraph_cuts=nsub, critical_subgraph_kinds=kinds, window_graphs=found)
json.dump(res, open(out_path, "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "window_graphs"}), "window graphs recorded:", len(found), flush=True)
