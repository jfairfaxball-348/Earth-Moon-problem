"""Replay the shared-atom equality circuit and both near-native right drawings."""
import base64
import gzip
import importlib.util
import itertools
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
p=HERE.parent/"2026-12-07-reseat-two-guarded-Ore-wings"/"audit.py"
s=importlib.util.spec_from_file_location("prev",p);old=importlib.util.module_from_spec(s);s.loader.exec_module(old)
e=old.edge
def clique(V):return {e(*p)for p in itertools.combinations(sorted(V),2)}

def verify(z):
    q=z["target"];n=q["n"];g,a,b=q["spine"];c,d=q["deleted_ore_edge"];A=set(q["common_body"])
    L=[set(v)for v in q["private_decks"]];W=set.union(*L,A);u,v=q["holes"]
    assert n==22 and len(A)==7 and {c,d}<=A and len(L)==2 and all(len(B)==6 for B in L)
    assert set(range(n))==W|{g,a,b} and len(W)==19
    E={e(*f)for f in q["edges"]};S=clique(A)-{e(c,d)}
    for B in L:
        S|=clique(B)
        which=[]
        for w in B:
            (t,)=tuple(t for t in (c,d)if e(w,t)in E)
            which.append(t)
            S.add(e(w,t))
        assert set(which)=={c,d}
    assert all(h in B for h,B in zip((u,v),L)) and q["extra_common_neighbour"] in (c,d)
    S|={e(x,w)for x in (a,b)for w in W}|{e(g,w)for w in W-{u,v}}|{e(g,a),e(g,b),e(u,v)}
    assert E==S and len(E)==120 and e(a,b)not in E
    # In six colours the common five-clique forces c=d, but then its
    # hue is excluded from each private six-clique. Thus both decks
    # require seven. If a and b differ in a nine-word, g has a third
    # hue, which must occur at each deck's sole unseen vertex u or v.
    # The actual u-v edge makes that impossible.
    assert {w for w in range(n)if w not in (u,v) and e(w,u)in E and e(w,v)in E}=={a,b,q["extra_common_neighbour"]}
    old.proper(q["colouring9"],9,n,E)
    assert q["colouring9"][a]==q["colouring9"][b]
    assert max(map(len,old.nx.find_cliques(old.nx.Graph(sorted(E)))))==8
    F,counts=old.literal(z);M=z["quotient_map"]
    assert set(M)==set(range(n)) and len(M)==z["n"] and len(F)==len(E) and {e(M[x],M[y])for x,y in F}==E
    P=[{e(M[x],M[y])for x,y in z[f"edges_part{i}"]}for i in(1,2)]
    assert all(e(a,w)in P[0] and e(b,w)in P[1] for w in set.union(*L))
    ph=[i for i,X in enumerate(P)if e(u,v)in X];assert len(ph)==1
    j=ph[0]
    print("right equality",n,len(E),"physical",z["n"],counts,"bridge page",j,"third common face role",q["extra_common_neighbour"])

if __name__=="__main__":
    for f in sorted(HERE.glob("right-*.json.gz.b64")):
        verify(json.loads(gzip.decompress(base64.b64decode(f.read_bytes()))))
