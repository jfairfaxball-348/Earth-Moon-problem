"""Check a common old palette on every archived adjacent-pair motif."""
import argparse,gzip,json
from pathlib import Path
def gz(p):return json.loads(gzip.decompress(p.read_bytes()))
def main():
    q=argparse.ArgumentParser();q.add_argument('certificate',type=Path);q.add_argument('old_atlas',type=Path);q.add_argument('actual_pairs',type=Path);a=q.parse_args()
    r=json.loads(a.certificate.read_text())
    G=gz(a.old_atlas);C=gz(a.actual_pairs);n=G['root']['n'];c=r['palette']
    E={tuple(e) for j in (1,2) for e in G['root'][f'edges_part{j}']}
    assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in E)
    seen=set()
    for x in C:
        W={tuple(e) for j in (1,2) for e in x[f'edges_part{j}']}
        assert x['n']==n+2 and (n,n+1) in W and {e for e in W if e[1]<n}==E
        A,B=[tuple(u for u in range(n) if (u,v) in W) for v in (n,n+1)]
        seen.add(tuple(sorted((A,B))))
        L=[set(range(9))-{c[u] for u in Q} for Q in (A,B)]
        assert all(L) and len(L[0]|L[1])>=2
    assert len(seen)==r['distinct_motifs'] and len(C)==r['controls']
    W=[sum(1<<i for i,t in enumerate(c) if t==k) for k in range(9)]
    for R in G['rows']:
        F=[]
        for i in R['pages']:
            F.append({sum(1<<k for k,w in enumerate(W) if m&w) for m in G['support_pages'][i]['support_masks']})
        assert any(x|y==511 for x in F[0] for y in F[1])
    print('this palette fails at least one independently possible star in each of',len(G['rows']),'old splits')
    print('one old palette extends each of',len(seen),'distinct adjacent-pair motifs',len(C),'recorded layouts')
if __name__=='__main__':main()
