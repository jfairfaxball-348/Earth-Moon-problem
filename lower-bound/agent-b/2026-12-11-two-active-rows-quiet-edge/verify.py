#!/usr/bin/env python3
"""Check the actual two-row host and count A's prototype vertices incident to edges."""
from pathlib import Path
import json,itertools as I
from rotation_replay import verify_pages,edge
from agent_a_replay import words,verify as replay

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    h=D['host'];E=verify_pages(h);a=h['source'];F=verify_pages(a)
    assert h['n']==24 and len(E)==122 and a['n']==12
    x,y=h['ref'];w,z=h['anchors']
    assert E==F|{(u+12,v+12)for u,v in F}|{edge(u,v)for u,v in I.product((x,w),(y,z))}
    assert edge(x,w)in F and edge(y,z)in E
    assert {edge(u,v)for u,v in I.combinations(sorted((x,y,w,z)),2)}<=E
    assert not next(words(12,F,8),None)
    t=0
    for q in words(12,F,9):
        assert sum(q[tip]==q[a['ref']]for tip in a['slots'])==1
        t+=1
    assert t>0
    assert h['rows']==[[[a['ref'],v]for v in a['slots']],[[a['ref']+12,v+12]for v in a['slots']]]
    q=h['word9'];assert len(q)==24 and all(0<=c<9 for c in q)and all(q[u]!=q[v]for u,v in E)
    print('24/122 exactly nine: two independently active distinct rows and two actual quiet anchor sites')
    for d in D['agent_a_prototypes']:
        replay(d)
        F0={tuple(e)for e in d['edges']};active={v for e in F0 for v in e}
        assert len(active)==17 and len(F0)>6*len(active)-12
        print(f"{d['n']}/{len(F0)}: removing its isolated label leaves {len(active)}/{len(F0)}, exceeding Euler cap 90")
if __name__=='__main__':main()
