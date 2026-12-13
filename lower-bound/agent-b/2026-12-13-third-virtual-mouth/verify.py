"""Native 52/277, preserved ordinary-nine flag table and three literal nonedges with forced inequality."""
from pathlib import Path
from itertools import combinations
import json
from colorproof import decision
from rotation import sheet
def edge(a,b):return tuple(sorted((a,b)))
def chart(d):
    P=[set(map(tuple,R))for R in d['pages']]
    assert len(P)==2 and len(d['rot'])==2 and not P[0]&P[1]
    for Q,R in zip(P,d['rot']):sheet(d['n'],Q,R)
    return set.union(*P)
def K0(M,S):return {edge(M[a],M[b])for a,b in combinations(S,2)}
def main():
    D=json.loads(Path(__file__).with_name('evidence.json').read_text());S=D['source'];T=D['target'];R=D['right']
    E=chart(S);F=chart(T);J=chart(R);names=set(R['names']);x=R['root'];p,q=R['heads'];z=T['mouth']
    U=set(R['kernel']);G={f for f in J if set(f)<=U}
    assert T['n']==52 and S['n']==51 and len(F)==277 and len(E)==272
    assert len(G)==63 and E&{edge(u,v)for u,v in combinations(range(18),2)}==J
    assert names==set(T['names']) and z==51 and x==15 and {p,q}=={16,17}
    assert F==E|{edge(z,v)for v in names} and all(edge(x,u)not in F for u in (p,q,z))
    assert all(edge(u,v)in F for u in (p,q,z)for v in names)
    J0=G|{edge(x,u)for u in names};assert len(J0)==68
    Q=next(A for A in combinations(sorted(U),9)if set(combinations(A,2))<=J0)
    assert decision(18,J0,9,Q)[0]is None
    assert decision(18,G,8)[0] is None  # actual rank-nine restriction
    def words(w,hold,kind):
        assert len(w)==51 and len(set(w))==9 and all(w[u]!=w[v]for u,v in E-{hold})
        assert sum((w[a]==w[b])<<k for k,(a,b)in enumerate(S['flags']))==kind
        a=min(set(range(9))-{w[v]for v in names});w=w+[a]
        assert len(set(w))==9 and all(w[u]!=w[v]for u,v in F-{hold})
        assert all(w[x]!=w[v]for v in (p,q,z))
    for k in (0,1,2,4):words(S['masks'][str(k)],(None,None),k)
    hold=tuple(S['held']);assert hold in F and tuple(T['hold'])==hold
    words(S['before_word'],hold,3)
    assert set(S['tips'])=={u for u,v in S['flags']} and all(v==x for u,v in S['flags']) and S['flags']==T['flags']
    assert all(f in F for f in combinations(sorted(S['tips']),2))
    assert len(T['word9'])==52 and all(T['word9'][u]!=T['word9'][v]for u,v in F)
    for d in json.loads(Path(__file__).with_name('folds.json').read_text()):
        C=chart(d);assert d['n']==51 and len(C)==274 and C==set(map(tuple,d['edges']))
        J0={u:u for u in range(52)}
        for a,b in d['folds']:
            assert a in S['tips'] and b==5 and (edge(a,b)not in F)
            J0[a]=b
        N={v:i for i,v in enumerate(sorted(set(J0.values())))}
        M={u:N[v]for u,v in J0.items()}
        assert len({M[v]for v in range(18)})==18
        assert C=={edge(M[u],M[v])for u,v in F}
        Q0=[(M[u],M[v])for u,v in S['flags']]
        assert Q0==list(map(tuple,d['flags']))
        C0=tuple(d['hold']);assert C0==edge(*map(M.get,hold)) and C0 in C
        assert K0(M,S['tips'])<=C
        def word0(w,G,k):
            assert len(w)==51 and all(0<=x<9 for x in w)
            assert all(w[u]!=w[v]for u,v in G)
            assert sum((w[u]==w[v])<<i for i,(u,v)in enumerate(Q0))==k
        for a in (0,1,2,4):word0(d['modes'][str(a)],C,a)
        if isinstance(d['before'],list):word0(d['before'],C-{C0},3)
        print('51/274 real absorbed tip on the enlarged wing, exact empty and singleton masks')
    print('52/277 native, three virtual inequalities from the same reference, full reserve mask table')
if __name__=='__main__':main()
