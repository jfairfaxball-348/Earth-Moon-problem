"""Verify literal K9 linking certificates, without relying on a search timeout."""
from pathlib import Path
import itertools as I,json
def e(u,v):return (min(u,v),max(u,v))
def main():
    A=json.loads(Path(__file__).with_name('certificate.json').read_text())
    assert len(A)==10
    for d in A:
        g=d['graph'];n=g['n'];F={e(*q)for q in g['edges']};c=d['link'];a=c['a'];Y=set(c['Y'])
        assert len(F)==len(g['edges']) and all(0<=u<v<n for u,v in F)
        assert len(Y)==8 and a not in Y and all(e(*q)in F for q in I.combinations(Y,2))
        C={y for y in Y if e(a,y)not in F}
        W={int(k):set(t)for k,t in c['merged_cliques'].items()}
        assert C==set(W) and C
        for u,Z in W.items():
            assert a not in Z and not Y&Z and len(Z)==8
            assert all(e(*q)in F for q in I.combinations(Z,2))
            assert all(e(a,z)in F or e(u,z)in F for z in Z)
        if d['kind']=='reduced':
            w=g['word10'];assert len(w)==n and len(set(w))==10 and all(w[u]!=w[v]for u,v in F)
        else:
            # An independent five is absent iff every five-subset contains an edge.
            A0=[((1<<n)-1)^(1<<i) for i in range(n)]
            for u,v in F:A0[u]&=~(1<<v);A0[v]&=~(1<<u)
            def hit(M,k):
                if k==0:return True
                while M.bit_count()>=k:
                    b=M&-M;M^=b;x=b.bit_length()-1
                    if hit(M&A0[x],k-1):return True
                return False
            assert n==37 and not hit((1<<n)-1,5)
        print(d['kind'],d['index'],n,len(F),'non-biplanar by checked linking',a,sorted(C))
if __name__=='__main__':main()
