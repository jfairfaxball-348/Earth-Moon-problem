#!/usr/bin/env python3
"""Replay the six-edge parity certificate without a SAT solver."""
from itertools import combinations
import json
from pathlib import Path
D=Path(__file__).parent
x=json.loads((D/'example.json').read_text())
d=x['source'];n=d['n'];E=set(map(tuple,d['edges']));T=[q for q in combinations(range(n),3) if set(combinations(q,2))<=E]
assert n==47 and len(E)==6*n-12
w=d['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in E)
F=set(map(tuple,x['star_edges']));e=tuple(x['forcing_edge'])
assert len(F)==5 and F<=E and e not in F and e in E
odd=[q for q in T if len(F&set(combinations(q,2)))%2]
choices=[q for q in T if set(e)<=set(q)]
assert len(odd)==1 and len(choices)==2 and odd[0] in choices
print('single odd candidate triangle',odd[0],'forced by',e,'possibilities',choices)
