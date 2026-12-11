"""Independent colour replay and triangle-free cross certificate for Agent A's seven targets."""
from pathlib import Path
import collections as C,itertools as I,json
def main():
    rows=json.loads(Path(__file__).with_name('certificate.json').read_text())
    exact=[156,157,156,157,154,155,154]
    for row,want in zip(rows,exact,strict=True):
        n=row['n'];F=set(map(tuple,row['edges']));assert len(F)==len(row['edges']) and n==38
        E=[0]*n;full=(1<<n)-1
        for u,v in F:
            assert 0<=u<v<n
            E[u]|=1<<v;E[v]|=1<<u
        w=row['word10'];assert len(w)==n and len(set(w))==10 and all(w[u]!=w[v]for u,v in F)
        def independent_sets(k):
            def rec(U,s,j):
                if j==0:yield s;return
                while U.bit_count()>=j:
                    b=U&-U;U^=b;a=b.bit_length()-1
                    yield from rec(U&~E[a],s|b,j-1)
            return rec(full,0,k)
        M=list(independent_sets(5))
        assert M and len(M)==row['independent5_count'] and next(independent_sets(6),None) is None
        assert all(a&b for a,b in I.combinations(M,2))
        Q=full
        for a in M:Q&=a
        assert not Q
        col=[u for u,k in enumerate(row['column_sizes'])for _ in range(k)]
        assert len(col)==n
        H=C.Counter(tuple(sorted((col[u],col[v])))for u,v in F if col[u]!=col[v])
        triangles=[tuple(I.combinations(q,2)) for q in I.combinations(range(max(col)+1),3)
                   if all(e in H for e in I.combinations(q,2))]
        drop=min((sum(H[e]for e in set(q)),tuple(sorted(set(q)))) for q in I.product(*triangles))[1]
        B=sorted(H.keys()-set(drop))
        assert not any(all(e in B for e in I.combinations(q,2)) for q in I.combinations(range(max(col)+1),3))
        m=sum(H[e]for e in B);assert m==want>4*n-8
        print(row['label'],len(M),'independent five-sets; exact ten; cross',m,'>',4*n-8,'by deleting quotient pairs',drop)
if __name__=='__main__':main()
