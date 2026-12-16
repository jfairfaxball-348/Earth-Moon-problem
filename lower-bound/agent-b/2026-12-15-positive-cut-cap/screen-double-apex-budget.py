"""Return a literal nine-word in the fixed double-apex scope, or decline it."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
def screen(d):
    if d.get('n',d.get('num_vertices'))!=19:
        return {"status":"OUT-OF-SCOPE","reason":"requires 19 exact labels"}
    try:
        rows=[tuple(sorted(p))for p in d['edges']]
        if not all(len(p)==2 and all(type(u)==int for u in p) and 0<=p[0]<p[1]<19 for p in rows):
            return {"status":"OUT-OF-SCOPE","reason":"not simple labelled edges"}
    except (KeyError,TypeError,ValueError):
        return {"status":"OUT-OF-SCOPE","reason":"not simple labelled edges"}
    E=set(rows)
    if len(E)!=len(rows):
        return {"status":"OUT-OF-SCOPE","reason":"duplicate edges"}
    Q={tuple(p)for p in json.loads((ROOT/'double-apex-control.json').read_text())['edges']}
    if not Q<=E:
        return {"status":"OUT-OF-SCOPE","reason":"does not retain the exact core and both apex neighbourhoods"}
    if len(E)>102:
        return {"status":"NOT-BIPLANAR","reason":"19-site two-page Euler bound is 102"}
    adjacent=(17,18) in E
    K=sorted(E-Q-{(17,18)})
    for w0 in json.loads((ROOT/'double-apex-seven-words.json').read_text()):
        w=list(w0)+([7,8]if adjacent else [8,8])
        failures=[(u,v)for u,v in K if w[u]==w[v]]
        if not adjacent and len(failures)==1:
            w[failures[0][0]]=7
        if all(w[u]!=w[v]for u,v in E):
            return {"status":"NINE","word9":w,"scope":"fixed labelled 17/65 body with two universal apices"}
    raise AssertionError("covered scope did not produce a word")
