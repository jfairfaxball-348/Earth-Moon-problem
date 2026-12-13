"""Check the rank-ten proof of 37-site targets, not their unverified geometry."""
from pathlib import Path
import itertools as I,json
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
F=set(map(tuple,D['old_edges']));V=range(33);E=lambda x:set(I.combinations(sorted(x),2))
assert all(E(x)&F for x in I.combinations(V,5))
Q=[x for x in I.combinations(V,4)if not E(x)&F]
def k9(n,F):
    A=[0]*n
    for u,v in F:A[u]|=1<<v;A[v]|=1<<u
    def rec(M,k):
        if not k:return True
        while M.bit_count()>=k:
            a=M&-M;M^=a
            if rec(M&A[a.bit_length()-1],k-1):return True
        return False
    return rec((1<<n)-1,9)
for d in D['targets']:
    R=range(33,37);G=set(map(tuple,d['edges']));r=tuple(d['reserved'])
    assert d['n']==37 and len(G)<=210 and r in E(R)
    S=[set(L)for L in d['reader_supports']]
    assert G==F|E(R)|{(u,v)for v,L in zip(R,S)for u in L}
    assert all(set(q)&L for q in Q for L in S) and not k9(37,G)
    w=d['before_word'];u,v=r
    assert len(w)==37 and set(w)==set(range(9)) and w[u]==w[v]
    assert all(w[a]!=w[b]for a,b in G-{r})
    p=w[:];p[u]=9
    assert len(set(p))==10 and all(p[a]!=p[b]for a,b in G)
    link=d['link'];a=link['anchor'];Y=set(link['clique'])
    assert len(Y)==8 and a not in Y and E(Y)<=G
    missing={b for b in Y if tuple(sorted((a,b))) not in G}
    assert missing and missing==set(map(int,link['paths']))
    for b,S in link['paths'].items():
        b=int(b);U=set(S);assert len(U)==8 and not U&({a}|Y) and E(U)<=G
        assert all(tuple(sorted((a,u))) in G or tuple(sorted((b,u))) in G for u in U)
    print(f'{d["n"]}/{len(G)} exactly ten, no literal K9, but a literal K9 linking obstruction rules out biplanarity.')
