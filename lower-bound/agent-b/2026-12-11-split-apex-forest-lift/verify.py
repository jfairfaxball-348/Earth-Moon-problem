#!/usr/bin/env python3
"""Replay the native split-apex module used in the forest-lift theorem."""
from pathlib import Path
import json
from itertools import combinations
from rotation_replay import verify_pages

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    E=verify_pages(d);assert d['n']==13 and len(E)==61 and list(map(len,d['pages']))==[32,29]
    U=set(d['body']);a,b=d['ports']
    assert U==set(range(11)) and (a,b)==(11,12) and (a,b) not in E
    K={v for v in U if sum(tuple(sorted((u,v)))in E for u in U-{v})==10}
    R=U-K
    assert len(K)==6 and len(R)==5
    assert all((x,y)in E for x,y in combinations(sorted(K),2))
    assert all(tuple(sorted((x,y)))in E for x in K for y in R)
    assert all(sum(tuple(sorted((x,y)))in E for y in R-{x})==2 for x in R)
    assert all(sum((x,y)in E for y in (a,b))==1 for x in U)
    # A monochromatic port pair would exclude its colour from the entire
    # nine-chromatic 11-site join. A concrete proper nine-word proves feasibility.
    w=d['word9'];assert len(w)==13 and set(w)==set(range(9)) and w[a]!=w[b]
    assert all(w[x]!=w[y]for x,y in E)
    assert all(a not in q for q in d['pages'][1])
    print('native 13/61 forced inequality; terminal 11 is isolated in the 29-edge layer')
if __name__=='__main__':main()
