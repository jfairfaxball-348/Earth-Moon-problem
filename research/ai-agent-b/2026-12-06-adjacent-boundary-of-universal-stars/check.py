"""Verify actual adjacent-pair counterexamples to using the same inherited palette."""
import argparse,collections,gzip,json
from pathlib import Path
import networkx as nx
def load(p):return json.loads(gzip.decompress(p.read_bytes()))
def main():
    p=argparse.ArgumentParser()
    p.add_argument('controls',type=Path);p.add_argument('archive',type=Path);p.add_argument('palettes',type=Path)
    a=p.parse_args();D=load(a.controls);Z=load(a.archive)
    pal={r['id']:r['universal_palette'] for r in json.loads(a.palettes.read_text())}
    rows={r['id']:r for r in Z['rows']}
    n=Z['root']['n'];seen=set();count=collections.Counter()
    for q in D:
        i=q['source_split'];j=q['xy_page']
        assert (i,j) not in seen and j in (0,1);seen.add((i,j))
        Q=[{tuple(e) for e in q[f'edges_part{k}']} for k in (1,2)]
        old=[{tuple(e) for e in Z['support_pages'][r0]['edges']} for r0 in rows[i]['pages']]
        assert q['n']==n+2 and not Q[0]&Q[1] and (n,n+1) in Q[j]
        assert [{e for e in O if e[1]<n} for O in Q]==old
        for F in Q:
            assert all(0<=u<v<n+2 for u,v in F)
            G=nx.Graph();G.add_nodes_from(range(n+2));G.add_edges_from(sorted(F))
            assert nx.check_planarity(G)[0]
        c=q['colouring9'];E=set.union(*Q)
        assert len(c)==n+2 and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in E)
        p0=pal[i];assert p0==q['old_colouring']
        k=q['omitted_colour']
        for v in (n,n+1):assert set(range(9))-{p0[u] for u in range(n) if (u,v) in E}=={k}
        count[j]+=1
    print('actual proper-nine controls block the selected inherited palette in',len(seen),
          'split/page cases, on',len({i for i,j in seen}),'different old splits',dict(count))
if __name__=='__main__':main()
