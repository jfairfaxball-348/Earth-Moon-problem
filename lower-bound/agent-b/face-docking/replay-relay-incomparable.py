"""Compare A's relocated receiver against B's detached receiver."""
from itertools import product
import json
from pathlib import Path
import sys

d,B,A=(json.loads(Path(f).read_text()) for f in sys.argv[1:])
n=b=d["board_n"]
assert n==31 and A["n"]==B["n"]==37
assert {tuple(z)for z in A["predecessor"]["edges"]}=={tuple(z)for z in B["edges"]}
E={p:set(map(tuple,G["edges"]))for p,G in (("A",A),("B",B))}
def trunc(F):return {z for z in F if z[1]<36}
assert trunc(E["A"])==trunc(E["B"])
assert {z for z in E["B"] if z[0]>=b and z[1]==36}==set()
assert {z for z in E["A"] if z[0]>=b and z[1]==36}=={(32,36)}
def extends(F,w):
    assert len(w)==b and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in F if v<b)
    L=[set(range(9))-{w[u]for u in range(b)if (u,v)in F}for v in range(b,37)]
    T={(u-b,v-b)for u,v in F if u>=b}
    R={s for s in product(*L) if all(s[u]!=s[v]for u,v in T)}
    D={s[1]for s in product(*L[:-1])if all(s[u]!=s[v]for u,v in T if v<5)}
    # An edge between colour sets is impossible iff one is empty or
    # their union is the same singleton. No other comparison meets 36.
    assert bool(R)==(bool(D and L[-1]) and ((1,5)not in T or len(D|L[-1])>=2))
    return R
for row in d["cases"]:
    w=row["board"]
    for p,F in E.items():
        R=extends(F,w)
        assert len(R)==row[p+"_count"]
        if R:
            assert tuple(row[p+"_tail"]) in R
    print(f"B: {row['B_count']}; A: {row['A_count']}")
