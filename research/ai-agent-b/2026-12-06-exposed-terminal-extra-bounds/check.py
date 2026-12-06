"""Check finite palette and old-geometry premises of both terminal bounds."""
import argparse,collections,gzip,itertools,json
from pathlib import Path
def main():
    p=argparse.ArgumentParser();p.add_argument('evidence',type=Path);p.add_argument('old_atlas',type=Path);a=p.parse_args()
    z=json.loads(a.evidence.read_text());G=json.loads(gzip.decompress(a.old_atlas.read_bytes()))['root']
    E0={tuple(e) for k in (1,2) for e in G[f'edges_part{k}']}
    def inspect(q,N,nE,eq):
        g=q['root'];n=g['n'];P=g['ports'];V=g['old_labels'];E={tuple(e) for e in g['edges']}
        assert len(set(V))==len(V)==n==N and len(E)==nE
        assert {V[x] for x in P}=={7,8} and {tuple(sorted((V[u],V[v]))) for u,v in E}=={e for e in E0 if set(e)<=set(V)}
        assert tuple(sorted(P)) not in E
        pal=q['palettes']
        for c in pal:
            assert len(c)==n and set(c)<=set(range(9))
            assert (c[P[0]]==c[P[1]])==eq and all(c[u]!=c[v] for u,v in E)
        return n,P,E,pal
    n,P,E,A=inspect(z['left'],19,95,False)
    seen={};duplicates=0
    for S in itertools.combinations(range(n),5):
        signature=[]
        for p0 in A:
            m={p0[i] for i in S}
            if len(m)!=5:break
            signature.append(sum(1<<u for u in m))
        else:
            k=tuple(signature)
            assert k not in seen
            seen[k]=S
            assert any(all(e in E for e in itertools.combinations(Q,2)) for Q in itertools.combinations(S,4))
    assert len(seen)==254
    n,P,E,A=inspect(z['right'],21,98,True)
    a0,b0=P
    assert not any(tuple(sorted((a0,u))) in E and tuple(sorted((b0,u))) in E for u in range(n) if u not in P)
    W=[[sum(1<<u for u,x in enumerate(p) if x==t) for t in range(9)] for p in A]
    for S in itertools.combinations(range(n),17):
        M=sum(1<<u for u in S)
        assert any(any(not M&K for K in Q) for Q in W)
    print('left: 254 unique rainbow support signatures, each containing a literal K4')
    print('right: all 17-contacts covered by',len(W),'terminal-equal old palettes')
if __name__=='__main__':main()
