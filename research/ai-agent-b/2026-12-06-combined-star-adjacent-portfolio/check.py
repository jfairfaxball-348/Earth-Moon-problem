"""Replay one old palette over the complete star atlas and a finite edge portfolio."""
import argparse,gzip,json
from pathlib import Path
def read(p):return json.loads(gzip.decompress(p.read_bytes()))
def main():
    p=argparse.ArgumentParser()
    p.add_argument('certificate',type=Path);p.add_argument('old_atlas',type=Path);p.add_argument('edge_controls',type=Path)
    a=p.parse_args();c=json.loads(a.certificate.read_text())['palette'];G=read(a.old_atlas);R=read(a.edge_controls)
    n=G['root']['n'];E={tuple(e) for j in (1,2) for e in G['root'][f'edges_part{j}']}
    assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in E)
    C=[sum(1<<u for u,t in enumerate(c) if t==k) for k in range(9)]
    B=[{sum(1<<k for k,v in enumerate(C) if v&m) for m in q['support_masks']} for q in G['support_pages']]
    for r in G['rows']:
        X,Y=[B[i] for i in r['pages']]
        assert all(x|y!=511 for x in X for y in Y),r['id']
    Q=set()
    for x in R:
        G0={tuple(e) for j in (1,2) for e in x[f'edges_part{j}']}
        assert x['n']==n+2 and (n,n+1) in G0 and {e for e in G0 if e[1]<n}==E
        W=tuple(sorted(tuple(u for u in range(n) if (u,v) in G0) for v in (n,n+1)))
        Q.add(W)
        L=[set(range(9))-{c[u] for u in s} for s in W]
        assert all(L) and len(L[0]|L[1])>=2
    assert len(G['rows'])==181 and len(Q)==181 and len(R)==362
    print('verified a single palette across',len(G['rows']),'all-embedding old splits and',len(Q),'recorded adjacent motifs')
if __name__=='__main__':main()
