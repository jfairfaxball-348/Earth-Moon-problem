#!/usr/bin/env python3
"""Replay labelled overlap certificates; the theorem itself is elementary."""
from pathlib import Path
import json,itertools as it
F=Path(__file__).with_name('controls.json')
for x in json.loads(F.read_text()):
 n=x['n'];E=set(map(tuple,x['edges']))
 assert len(E)==len(x['edges']) and all(0<=u<v<n for u,v in E)
 X,Y=map(set,(x['pieces'][0],x['pieces'][-1]))
 assert X&Y=={n-2,n-1}
 for S in (X,Y):
    assert len(S)==12 and sum(u in S and v in S for u,v in E)==6*len(S)-12
 assert x['body_order']==n-2
 assert all(tuple(sorted((u,v))) in E for u in (n-2,n-1) for v in range(n) if v!=u)
 print(x['modules'],n,'two saturated end pieces meet in the apex pair')
