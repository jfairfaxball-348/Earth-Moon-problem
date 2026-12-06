"""Verify old palettes that extend every compatible star in the chosen split."""
import argparse,gzip,json
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument('receipt',type=Path);p.add_argument('star_atlas',type=Path);a=p.parse_args()
    q=json.loads(a.receipt.read_text());z=json.loads(gzip.decompress(a.star_atlas.read_bytes()))
    r=[dict(id=i,universal_palette=q['palettes'][k]) for i,k in q['rows']]
    assert len(r)==len(z['rows'])
    n=z['root']['n'];E={tuple(e) for i in (1,2) for e in z['root'][f'edges_part{i}']}
    S={k['id']:k for k in z['rows']};seen=set()
    for y in r:
        i=y['id'];assert i in S and i not in seen;seen.add(i)
        q=S[i];c=y['universal_palette']
        assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in E)
        W=[sum(1<<j for j,t in enumerate(c) if t==k) for k in range(9)]
        def col(m):return sum(1<<k for k,w in enumerate(W) if w&m)
        U,V=[set(col(m) for m in z['support_pages'][k]['support_masks']) for k in q['pages']]
        assert all(x|y!=511 for x in U for y in V),(i,U,V)
    print('verified one universal palette on each of',len(seen),'old splits')
if __name__=='__main__':main()
