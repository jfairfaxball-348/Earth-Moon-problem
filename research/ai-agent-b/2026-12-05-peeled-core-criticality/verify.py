"""Replay a complete edge-critical table (proper nine-colourings after any edge deletion)."""
import gzip,json,itertools as it
from pathlib import Path
D=Path(__file__).resolve().parent

def read(p):return json.loads(gzip.decompress(p.read_bytes()))
def check_clique_number(N,U,k):
    if k==0:return True
    while U.bit_count()>=k:
        b=U&-U;U^=b
        if check_clique_number(N,U&N[b.bit_length()-1],k-1):return True
    return False

def main():
    U=read(D/'evidence.json.gz')
    H={x['id']:x for x in read(D.parent/'2026-12-05-order32-peeled-cores'/'evidence.json.gz')['cores']}
    for row in U['complete_tables']:
        i=row['id'];w=H[i];h=w['core'];n=h['n'];E={tuple(e) for e in h['edges']}
        assert n==32 and len(E)==len(h['edges']) and set(it.chain.from_iterable(E))==set(range(n))
        c=h['ten_certificate'];M=h['markers'];C=h['mark_capacities']
        assert len(c)==n and all(0<=x<10 for x in c) and all(0<=u<v<n and c[u]!=c[v] for u,v in E)
        assert set(it.combinations(sorted(M),2))<=E
        N=[((1<<n)-1)^(1<<v) for v in range(n)]
        for u,v in E:N[u]^=1<<v;N[v]^=1<<u
        assert not check_clique_number(N,(1<<n)-1,5)
        assert all(not check_clique_number(N,N[v],s) for v,s in zip(M,C))
        assert 36-sum(4-s for s in C)<n
        S=set()
        for p,d in row['edge_deletion_colourings']:
            e=tuple(p);assert e in E and e not in S
            assert len(d)==n and all(isinstance(x,int) and 0<=x<9 for x in d)
            assert all(d[u]!=d[v] for u,v in E-{e}) and d[e[0]]==d[e[1]]
            S.add(e)
        assert S==E
        parent=w['parent'];PE={tuple(e) for e in parent['edges']};P={j:set() for j in range(parent['n'])}
        for u,v in PE:P[u].add(v);P[v].add(u)
        for v,W in h['deletion_steps']:
            assert sorted(P[v])==W and len(W)<=8
            for u in W:P[u].remove(v)
            del P[v]
        L=h['source_labels'];assert sorted(P)==L
        T={u:j for j,u in enumerate(L)}
        assert E=={tuple(sorted((T[u],T[v]))) for u,V in P.items() for v in V if u<v}
        print(f'CHECKED: core {i}: exact ten, all {len(S)} single-edge deletions nine-colourable, parent peel verified')
if __name__=='__main__':main()
