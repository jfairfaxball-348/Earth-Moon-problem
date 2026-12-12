"""Check actual shared support labels while conserving A's complete original graph."""
import gzip,json
from pathlib import Path
from rotation_replay import edge,verify_pages
P=Path(__file__).parent
def E(Q):return {edge(*e)for e in Q}
def word(n,Q,w):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in Q)
def neighbors(Q,u):
    return {a if b==u else b for a,b in Q if u in (a,b)}
def main():
    s=json.loads(gzip.decompress((P/'certificate.json.gz').read_bytes()))
    p=P.parent/'2026-12-12-recursive-ore'/'certificate.json'
    if not p.exists():p=P.parent/'recursive_ore_checkpoint'/'certificate.json'
    old=json.loads(p.read_text())['native69']
    for d in s['charts']:
        B=s['originals'][d['old_index']];A=E(B['edges'])
        J=int(B['source'].rsplit('/',1)[-1])
        assert E(old[J]['pages'][0])|E(old[J]['pages'][1])<=A
        # The old native Ore donor proves rank at least nine.
        word(B['n'],A,B['word9'])
        M=d['map'];Q=set.union(*verify_pages(d))
        assert len(M)==B['n'] and set(M)==set(range(d['n']))
        assert Q=={edge(M[u],M[v])for u,v in A}
        assert (d['n'],len(Q))==(70,351)
        word(d['n'],Q,d['word9'])
        L=[]
        for u,v in B['twins']:
            assert edge(u,v)in A
            S=neighbors(A,u)-{v}
            assert S==neighbors(A,v)-{u}
            assert edge(M[u],M[v])in Q
            S0={M[w]for w in S}
            assert len(S0)==8
            assert S0<=neighbors(Q,M[u])&neighbors(Q,M[v])
            # Both same-neighbour tips need distinct colours; thus
            # every ordinary nine-word uses at most seven on S0.
            L.append(S0)
        assert L==list(map(set,d['supports'])) and L[0]&L[1]==set(d['actual_overlap'])
        assert len(L[0]&L[1])==1
        if d.get('support_modes'):
            for k0,p0 in d['support_modes'].items():
                k=int(k0);assert len(p0)==9-k+1
                for j,w in enumerate(p0,start=2*k-9):
                    word(d['n'],Q,w)
                    masks=[set(range(k)),set(range(j))|set(range(k,2*k-j))]
                    assert len(masks[0]&masks[1])==j
                    assert all({w[u]for u in Q}<=m for Q,m in zip(L,masks))
        print('native',d['n'],len(Q),'two A twins with actual shared support',d['actual_overlap'])
if __name__=='__main__':main()
