"""Replay literal disjoint comparison flags on 19-site native charts."""
from itertools import combinations
from pathlib import Path
from rotation_replay import edge,verify_pages
import json
HERE=Path(__file__).parent
def E(F):return {edge(*e) for e in F}
def pair(k):return set(combinations(sorted(k),2))
def check_base(d,E0):
    F=E(d['old_base']);U=set(range(11));T=pair(U)-F;Z=set(u for e in T for u in e)
    assert len(T)==len(Z)==5 and all(sum(u in e for e in T)==2 for u in Z)
    # Sulanke graph is K6+C5 and therefore needs nine colours.
    j=d['first_join'];M=j['image'];B=E(j['local_edges']);gap=edge(*j['local_gap'])
    assert gap not in B and B|{gap}==pair(range(9))
    cut=edge(*j['old_edge']);assert cut in F
    a,=U&set(M);assert a in cut and a in {M[u]for u in gap}
    b,=set(cut)-{a};c,={M[v]for v in gap}-{a}
    assert edge(b,c)==edge(*j['bridge'])
    J=(F-{cut})|{edge(M[u],M[v])for u,v in B}|{edge(b,c)}
    assert len(J)==85 and U|set(M)==set(range(19))
    # An 8-word on the Hajós union makes both deleted edge pairs
    # equal, contradicting the retained bridge. Then pull back along
    # the loopless image to obtain the same lower bound for E0.
    N=d['map'];assert len(N)==19 and set(N)==set(range(18))
    assert {edge(N[u],N[v])for u,v in J}==E0


def main():
    D=json.loads((HERE/'certificate.json').read_text())
    for d in D['charts']:
        N=d['n'];a=N-1;P=verify_pages(d);G=set.union(*P)
        assert N==19 and len(G)==99 and {(u,a)for u in range(a)}<=G
        Q=list(map(tuple,d['gaps']));assert len(Q)==3 and len(set(u for f in Q for u in f))==6
        assert not G.intersection(Q) and all(max(f)<a for f in Q)
        E0={f for f in G if a not in f}|set(Q)
        check_base(D['base_rank_proof'],E0)
        # The universal apex consumes one of the nine colours exclusively.
        # An all-different comparison word would therefore eight-colour E0.
        # Positive words below cover all 7 other masks, equivalently exact OR3.
        W=d['flag_words'];assert set(W)=={str(j)for j in range(1,8)}
        for j,p in W.items():
            assert len(p)==N and all(0<=c<9 for c in p)
            assert all(p[u]!=p[v]for u,v in G)
            m=sum(1<<i for i,(u,v)in enumerate(Q)if p[u]==p[v])
            assert m==int(j)
        print('native 19/99',list(map(len,P)),Q,'all 7 nonempty ordinary-nine modes, exactly OR3')
if __name__=='__main__':main()
