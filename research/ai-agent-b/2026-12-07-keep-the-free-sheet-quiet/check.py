"""Independently replay two whole-board lifts and the native two-column cell."""
import base64
import gzip
import importlib.util
import itertools
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("lifts",HERE.parent/"2026-12-07-reseat-two-guarded-Ore-wings"/"audit.py")
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)

def physical(z,target):
    n=z["n"];M=z["quotient_map"]
    F,sz=old.literal(z)
    assert len(M)==n and set(M)==set(range(target["n"]))
    E={old.edge(M[u],M[v]) for u,v in F}
    assert E=={old.edge(*f) for f in target["edges"]} and len(E)==len(F)
    for f in z["edges_part1"]:
        assert 0 not in {M[v] for v in f}
    old.proper(target["colouring10"],10,target["n"],E)
    return n,sz,E

def replay_native(source,lift,E):
    e=old.edge
    C={e(*f) for W in source["centre_pages"] for f in W}
    rows={tuple(z["rows"]) for z in source["cells"]}
    cols={tuple(z["columns"]) for z in source["cells"]}
    assert {(tuple(z["rows"]),tuple(z["columns"])) for z in source["cells"]}==set(itertools.product(rows,cols))
    for V, choices in [(set(range(1,12)),rows),(set(range(12,23)),cols)]:
        assert set.union(*(set(U) for U in choices))<=V
        for u in V-set.union(*(set(U) for U in choices)):
            assert e(0,u) in C
        A={f for f in C if set(f)<=V};J={u:i for i,u in enumerate(sorted(V))}
        assert not old.kcolour(range(len(J)),{e(J[u],J[v]) for u,v in A},8)
    for z in source["cells"]:
        d=z["donor_n"];start=z["start"]
        V=set(range(start,start+d));A={f for f in E if set(f)<=V}
        assert not old.kcolour(range(d),{e(u-start,v-start) for u,v in A},8)
        for u,r,c in itertools.product(V,z["rows"],z["columns"]):
            assert any(e(u,w) in E for w in (0,r,c))
    # In any nine-colouring each centre has the guard hue somewhere in
    # its residual selectors. Their cell's donor would then avoid that hue.
    (fixed,)=tuple(z for z in source["cells"] if not z["aliases"])
    S={e(*f) for W in fixed["pages"] for f in W}
    assert len(S)==84
    assert (fixed["rows"],fixed["columns"])==([1],[13,17])
    for Z in (source,lift):
        M=Z["quotient_map"];F={e(*f) for a in ("edges_part1","edges_part2") for f in Z[a]}
        V={u for f in F if e(*(M[v] for v in f)) in S for u in f}
        assert len(V)==18 and len({M[v] for v in V})==18
        assert {e(M[u],M[v]) for u,v in F if {u,v}<=V and e(M[u],M[v]) in S}==S

if __name__=="__main__":
    for n,m,a,b,sz in [(158,924,192,190,[463,461]),(162,944,197,194,[467,477])]:
        data=json.loads(gzip.decompress(base64.b64decode((HERE/f"guard-{n}-{m}.json.gz.b64").read_bytes())))
        source,lift=data["source"],data["lift"]
        assert source["target"]==lift["target"]
        nr,pr,E=physical(source,source["target"]); nl,pl,F=physical(lift,lift["target"])
        assert (nr,nl,pl)==(a,b,sz) and E==F
        if n==158:replay_native(source,lift,E)
        print(n,m,"unchanged target;",nr,"to",nl,"physical labels, quiet guard,",pl)
