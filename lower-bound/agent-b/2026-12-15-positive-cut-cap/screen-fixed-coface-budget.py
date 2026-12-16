"""Recognize labelled fixed-page augmentations of the archived veto charts."""
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parent

def screen(d):
    def edge_rows(rows,n):
        q=[tuple(p)for p in rows]
        if any(len(p)!=2 or not all(type(u)==int for u in p) or not 0<=p[0]<p[1]<n for p in q):
            raise ValueError("not simple edges")
        if len(q)!=len(set(q)):
            raise ValueError("duplicate list entries")
        return set(q)
    try:
        n=d['n']
        P=[edge_rows(p,n)for p in d['pages']]
        if len(P)!=2 or P[0]&P[1] or P[0]|P[1]!=edge_rows(d['edges'],n):
            raise ValueError("not an edge partition")
    except (KeyError,TypeError,ValueError):
        return {"status":"OUT-OF-SCOPE","reason":"requires two labelled simple pages"}
    for source,row in json.loads((ROOT/'fixed-coface-words.json').read_text()).items():
        A=json.loads((ROOT/source).read_text())
        if A['n']!=n:
            continue
        omitted=[(e,j)for j,p in enumerate(A['pages'])for e in map(tuple,p)if e not in P[j]]
        if len(omitted)>1:
            continue
        words={(tuple(f),j):w for f,j,w in row['exceptions']}
        w=words.get(omitted[0],row['word9']) if omitted else row['word9']
        if all(w[u]!=w[v]for e0 in P for u,v in e0):
            return {"status":"NINE","word9":w,"scope":source,"old_page_omissions":omitted}
        return {"status":"NO-COLOUR-WITNESS","reason":"an added edge conflicts with the archived word; no geometry verdict here"}
    return {"status":"OUT-OF-SCOPE","reason":"not an archived chart with at most one old page omission"}
