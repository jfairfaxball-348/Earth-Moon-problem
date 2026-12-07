"""Check explicit colour words, coverage, and two actual pages, without a search solver."""
import json
import runpy
from pathlib import Path

import networkx as nx

P=Path(__file__).resolve().parent
M=runpy.run_path(str(P.parent/'2026-12-07-rim-offset-donor-routing'/'check.py'))

def main():
    for f in sorted(P.glob('control-*.json')):
        M['new_example'](f)
        z=json.loads(f.read_text());q=z['target']
        assert q['n']==71 and q['mode']=='rim'
        assert f.stem==f'control-{len(q["edges"])}'
        D=[M['donor'](a) for a in q['donors']]
        V={u for K,R,F in D for u in K|R}|set(q['regulators'])
        F=set(map(tuple,q['edges']));H=nx.Graph(sorted(F))
        assert len(V)==14 and H.subgraph(V).number_of_edges()<=72
        assert H.subgraph(V).number_of_edges()==81-sum(map(len,q['omitted_bags']))
        for g,(K,R,_),O in zip(q['regulators'],D,q['omitted_bags'],strict=True):
            assert set(O)=={v for v in K|R if M['e'](v,g)not in F}
        P0=set.union(*(set(V0)for V0 in q['omitted_bags']))
        assert all(all(M['e'](u,v)in F for v in P0) for u in q['indirect_centres'])
        print('guarded donor edges:',H.subgraph(V).number_of_edges(),'omissions:',list(map(len,q['omitted_bags'])),'actual guard-pair alternatives:',q['indirect_centres'])

if __name__=='__main__':main()
