"""Recover the exact native two-port body inside each actual rehosted chart."""
import importlib.util
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
PREV=HERE.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"
spec=importlib.util.spec_from_file_location("rehost",PREV/"check.py")
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
C,R,x,Y=old.host()
p=HERE.parent/"2026-12-07-draw-the-six-ore-donor"/"literal-14-65.json"
_,D,A=old.atom.atom(json.loads(p.read_text()))
host=old.load(PREV/"host-source.json.gz.b64")
H=[{old.e(*f) for f in host[f"edges_part{i}"]} for i in (1,2)]
for f in sorted(HERE.glob("preseated-*.json.gz.b64")):
    z=old.load(f);old.audit(z,C,R,x,Y,D,A)
    q=z["target"];I={int(u):v for u,v in q["body_map"].items()};w=q["shared_role"];r=I[q["body_reserve"]]
    assert r==26 and z["quotient_map"].count(r)==1 and z["quotient_map"][:39]==list(range(39))
    P=[{old.e(*f) for f in z[f"edges_part{i}"]} for i in (1,2)]
    assert all(T<=W for T,W in zip(H,P))
    U=set(I.values());B=[{f for f in W if set(f)<=U} for W in P]
    h=q["body_deleted_anchor"]
    assert set.union(*B)=={old.e(I[u],I[v]) for u,v in D if h not in (u,v)}
    G=[old.old.nx.Graph(sorted(W)) for W in B]
    for V in G:V.add_nodes_from(U)
    Q=[j for j in (0,1) if not old.old.nx.has_path(G[j],w,r)]
    assert len(Q)==1 and old.e(w,r) in B[1-Q[0]]
    print("quiet sheet",Q[0],"reserve/joint component orders",
          tuple(len(old.old.nx.node_connected_component(G[Q[0]],v)) for v in (r,w)),
          "body layer sizes",list(map(len,B)))
