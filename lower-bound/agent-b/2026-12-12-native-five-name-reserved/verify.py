#!/usr/bin/env python3
"""Verify the five-name forcing, proper nine-words, the spherical layers and the hereditary dock cap."""
from pathlib import Path
from itertools import combinations
import json
from rank_and_rotation import chart, edge
from colorproof import decision
def main():
    D=json.loads(Path(__file__).with_name('certificates.json').read_text())
    R=json.loads(Path(__file__).with_name('kernel-edge-deletion-words.json').read_text())
    assert len(D)==3 and R['n']==13
    for d in D:
        E=chart(d);x=d['root'];y,z=d['heads'];S=set(d['names']);U=set(d['kernel']);h=edge(y,z)
        assert d['n']==18 and len(E)==86 and [x,y,z]==[15,16,17]
        assert S=={3,5,11,12,13}
        assert {e for e in E if e[1]>x}=={edge(t,r)for t in (y,z)for r in S}|{h}
        V={u for u in range(x)if edge(u,x)in E}
        assert V.isdisjoint(S)
        for a in combinations(sorted(V),6):
            J=S|set(a);G=set(combinations(sorted(J),2))-E
            C={u for e in G for u in e}
            assert not(len(G)==len(C)==5 and all(sum(u in e for e in G)==2 for u in C))
        # The old geometry has a literal small activated obstruction, but not the
        # previous complete 11-site rank-nine body.
        F={e for e in E if set(e)<=U}
        assert len(U)==13 and S|{x}<=U and len(F)==63
        A=F|{edge(x,u)for u in S}
        assert len(A)==68>6*13-12
        T=sorted(U);M={u:i for i,u in enumerate(T)}
        Q={edge(M[u],M[v])for u,v in A}
        assert len(Q)==68 and Q=={tuple(e)for e in R['edges']}
        w=R['word10'];assert len(w)==13 and all(0<=c<10 for c in w)
        assert all(w[a]!=w[b]for a,b in Q)
        assert len(R['deletions'])==68 and {tuple(e)for e,w in R['deletions']}==Q
        for e,w in R['deletions']:
            assert len(w)==13 and all(0<=c<9 for c in w)
            assert w[e[0]]==w[e[1]]
            assert all(w[a]!=w[b]for a,b in Q-{tuple(e)})
        K=next(c for c in combinations(range(13),9)if all(e in Q for e in combinations(c,2)))
        w,ct=decision(13,Q,9,K)
        assert w is None
        # If x matched none of the five named sites, the same word would
        # colour A. Both mouths see every named site, so they differ from x.
        assert {int(k)for k in d['name_words']}==S
        for k,w in d['name_words'].items():
            assert len(w)==18 and all(0<=c<9 for c in w)
            assert all(w[u]!=w[v]for u,v in E)
            assert w[x]==w[int(k)] and all(w[u]!=w[x]for u in S-{int(k)})
            w=w[:];w[z]=w[y];assert all(w[u]!=w[v]for u,v in E-{h})
        projected={e for e in E if set(e)<=U|{y,z}}
        assert len(projected)==74
        # At p>0 the copy of the stock palette sharing the tips with this
        # 15-site restriction needs d>=6p duplicated edges.
        assert all(p*(p-1)//2+p+min(5,p)<6*p for p in range(1,10))
        print('18/86 with five named options and a true closing edge;',ct,'enumeration nodes; inherited 15/74 cap')
if __name__=='__main__':main()
