#!/usr/bin/env python3
"""Replay the actual guarded code and both simultaneous socket openings."""
from pathlib import Path
import json
from rotation_replay import verify_pages
from exit_projection import projection

def main():
    R=json.loads(Path(__file__).with_name('certificate.json').read_text())
    E=verify_pages(R);n=R['n']
    assert n==20 and len(E)==95 and list(map(len,R['pages']))==[49,46]
    assert R['marked']==[9,16,17,18,19]
    m=projection(n,E,R['marked'])
    assert set(m)=={(0,1,2,1,3),(0,1,2,2,3),(0,1,2,3,2),(0,1,2,3,4)}
    assert all({q[1],q[2]}!={q[3],q[4]}for q in m)
    assert sorted(R['opposite_slots'])==[[0,[16,17]],[1,[18,19]]]
    for j,e in R['opposite_slots']:
        assert e not in R['pages'][j] and e in R['pages'][1-j]
        verify_pages({'n':n,'pages':[R['pages'][j]+[e],[]],'rot':[R['ghost_rot'][j],[[]for u in range(n)]]})
    print('20/95: same four exact modes with both opposite-page sockets independently verified')
if __name__=='__main__':main()
