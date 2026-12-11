"""Verify a five-port donor with a real internal path and a real internal edge."""
import itertools as I,json
from pathlib import Path
from rotation_replay import edge as E,verify_pages
def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d in D:
        F=verify_pages(d);n=d['n'];V=set(range(11));R=set(range(11,n))
        assert n==16
        K={u for u in V if all(E(u,v)in F for v in V-{u})};C=V-K
        assert len(K)==6 and len(C)==5 and all(sum(E(i,j)in F for j in C-{i})==2 for i in C)
        X,Y=d['groups']
        assert len(X)==3 and len(Y)==2 and set(X)|set(Y)==R
        A,B=({v for v in V if E(v,T[0])in F}for T in (X,Y))
        assert A|B==V and not A&B and (len(A),len(B))==(6,5)
        assert all({v for v in V if E(v,u)in F}==N for T,N in ((X,A),(Y,B))for u in T)
        base={tuple(e)for e in d.get('real_edges',[])}
        assert F&set(I.combinations(sorted(R),2))==base and len(F)==78+len(base)
        inequality=base|{E(u,v)for u in X for v in Y}
        modepairs=list(I.combinations(sorted(R),2))
        expected=set()
        for C in I.product(range(5),repeat=5):
            if any(C[u-11]==C[v-11]for u,v in inequality):continue
            expected.add(''.join(str(int(C[u-11]==C[v-11]))for u,v in modepairs))
        assert set(d['boundary'])==expected
        for k,w in d['boundary'].items():
            assert len(w)==n and len(set(w))==9 and all(w[a]!=w[b]for a,b in F)
            assert k==''.join(str(int(w[a]==w[b]))for a,b in modepairs)
        print('native',n,len(F),list(map(len,d['pages'])),len(inequality),'inequalities and',len(expected),'exact partitions')
if __name__=='__main__':main()
