"""Replay labelled premises and the two-sheet capacity arithmetic."""
import itertools
import json
import base64
import gzip
from pathlib import Path
HERE = Path(__file__).resolve().parent

def edge(u, v):
    return tuple(sorted((u,v)))

def ordinary(k):
    return 1 if k==1 else 3*k-3

def marked(k, guard_edge_here):
    return ordinary(k) - (not guard_edge_here)

def maximum_left(s, require_two_nontrivial=False):
    u=[0]*(s-1)
    for r in range(1,s-1):
        u[r]=max(ordinary(k)+u[r-k] for k in range(1,r+1))
    def page(A,B,min_size):
        return max(marked(a,A)+marked(b,B)+u[s-1-a-b]
            for a in range(min_size,s-min_size) for b in range(min_size,s-a))
    lo=2 if require_two_nontrivial else 1
    return max(page(a,b,lo)+page(not a,not b,1) for a,b in itertools.product((False,True),repeat=2))

def audit_pair(p,n,m,d,L):
    z=json.loads(gzip.decompress(base64.b64decode(p.read_bytes())))
    z=z.get("lift",z)["target"]
    assert (z["n"],len(z["edges"]),z["left_donor_order"])==(n,m,d)
    g=z["guard"]; a,b=d,d+1; far=set(range(d+2,n))
    S={g,a,b};E={edge(*f)for f in z["edges"]}
    left={f for f in E if set(f)<=set(range(d+2))}
    right={f for f in E if set(f)<=far|S}
    assert left|right==E and left&right=={edge(g,a),edge(g,b)}
    assert len(right)==82 and len(far|S)==16 and len(left)==L
    C=set(range(d+9,n))
    assert len(C)==6
    assert {edge(u,v)for u,v in itertools.combinations(C|S,2)}-{edge(a,b)}<=right
    assert edge(a,b) not in E
    bound=maximum_left(d+2)
    assert bound==6*(d+2)-18
    assert maximum_left(d+2,True)==bound-1
    print(n,m,"left edges",L,"capacity",bound,"closed" if L>bound else "not excluded by first bound")
    if n==55:
        assert L>maximum_left(d+2,True)
        print("55/314 must split off a terminal on both pages; its forbidden ordinary cone transfers")

if __name__=="__main__":
    for n,m,d,L in [(29,160,14,80),(34,185,19,105)]:
        audit_pair(HERE.parent/"2026-12-07-reseat-two-guarded-Ore-wings"/f"wing-{n}-{m}.json.gz.b64",n,m,d,L)

    audit_pair(HERE/"new-wing-55-314.json.gz.b64",55,314,40,234)
