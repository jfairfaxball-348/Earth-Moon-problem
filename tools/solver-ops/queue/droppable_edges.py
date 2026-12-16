"""For given queue graphs: which single edges can go while the graph still needs 10 colours? Read-only, unproved scan."""
import json, sys, time
from pathlib import Path
Q = Path(__file__).resolve().parent
sys.path.insert(0, str(Q.parents[2] / "tools"))
import earth_moon_certificate as ev
from pysat.solvers import Glucose4

def needs_ten(n, edges, budget=200000):
    nv, clauses, choices, peeled = ev.colour_formula(n, edges, 9)
    if not choices:
        return False
    with Glucose4(bootstrap_with=clauses) as s:
        s.conf_budget(budget)
        r = s.solve_limited()
    return None if r is None else not r

limit = float(sys.argv[1])
for gid in sys.argv[2:]:
    start = time.time()
    n, edges, _ = ev.read_graph(Q / "inputs" / f"{gid}.json")
    whole = needs_ten(n, edges, 2000000)
    drop, unknown, tested = [], 0, 0
    for e in edges:
        if time.time() - start > limit:
            break
        r = needs_ten(n, [f for f in edges if f != e]); tested += 1
        if r: drop.append(e)
        elif r is None: unknown += 1
    print(json.dumps(dict(graph=gid, edges=len(edges), whole_needs_ten=whole, tested=tested, droppable=len(drop),
                          undecided=unknown, sample=drop[:6], seconds=round(time.time() - start))), flush=True)
