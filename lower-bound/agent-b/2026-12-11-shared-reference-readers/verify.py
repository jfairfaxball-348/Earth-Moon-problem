"""Standard-library verification of a shared real palette and its native two-axis fan."""
from pathlib import Path
import itertools as I,json
from rotation_replay import verify_pages,edge as E
P=Path(__file__).resolve().parent
def pairs(L):
    return {E(a,b)for a,b in I.combinations(L,2)}
def make_words(n,F,H,k=9):
    A=[{v if u==x else u for u,v in F if x in (u,v)}for x in range(n)]
    def go(W):
        if len(W)==n:yield W;return
        L,j=min([(set(range(k))-{W[v]for v in A[i]if v in W},i)for i in range(n)if i not in W],key=lambda z:(len(z[0]),z[1]))
        for c in L:yield from go(W|{j:c})
    yield from go(H)
def check(z):
    F=verify_pages(z);w=z['word9']
    assert len(w)==z['n'] and max(w)<9 and all(w[u]!=w[v]for u,v in F)
    return F
def spacious():
    d=json.loads((P/'spacious.json').read_text())
    F=check(d);O=verify_pages(d['old']);K=[0,1,2,3,6,10,11,12]
    assert (d['n'],len(F),list(map(len,d['pages'])))==(24,125,[65,60])
    M=[{int(u):v for u,v in p.items()}for p in d['maps']]
    assert set(M[0].values())&set(M[1].values())=={0,1}
    E0=set()
    for i,m in enumerate(M):
        assert m[5]==0 and m[7]==1
        Q=O-set(map(tuple,d['cuts'][i]))
        assert pairs(K)<=Q
        W=list(make_words(13,Q,dict(zip(K,range(8)))))
        assert len(W)==30
        assert all(any({w[x]for x in L}=={w[5],w[7]}for L in d['candidate_pairs'][i])for w in W)
        assert not list(make_words(13,Q,dict(zip(K,range(8))),8))
        E0|={E(m[u],m[v])for u,v in Q}
    assert E0==F
    print('24/125: both trimmed crowns still require nine and cover their same real reference edge.')

def main():
    t=json.loads((P/'charts.json').read_text());d=t['hinge'];F=check(d);s=t['readers'];S=check(s);r=t['frame'];R=check(r)
    O=verify_pages(d['old']);M=[{int(u):v for u,v in q.items()}for q in d['maps']]
    assert set(M[0].values())&set(M[1].values())=={0,1}
    assert d['ref']==[5,7] and all(m[5]==0 and m[7]==1 for m in M)
    C0=[0,1,2,3,6,10,11,12];assert pairs(C0)<=O
    assert (d['n'],len(F))==(24,129)
    Y=set()
    for k,m in enumerate(M):
        Q=O-set(map(tuple,d['cuts'][k]));Y|={E(m[u],m[v])for u,v in Q}
        assert pairs(C0)<=Q
        W=list(make_words(13,Q,dict(zip(C0,range(8)))))
        assert len(W)==14
        assert all(any({w[a],w[b]}=={w[5],w[7]}for a,b in d['candidate_pairs'][k])for w in W)
        assert all(w[7]in {w[v]for v in (3,4,9)}for w in W)
    assert F==Y
    assert (s['n'],len(S))==(26,138) and (24,25)in S
    assert S==F|{(24,25)}|{E(24+j,v)for j,m in enumerate(M)for v in {0,m[3],m[4],m[9]}}
    # Both readers avoid 0 by a real adjacency and 1 by the proved old
    # cover. Their edge then gives four globally different marked hues.
    mark0={0,1,24,25};Z=list(range(26,30));A={E(u,v)for u,v in I.product(mark0,Z)}
    assert (r['n'],len(R),r['frame'])==(30,160,sorted(mark0|set(Z)))
    assert R==S|A|pairs(Z)
    print('24/129 shared hinge, 26/138 adjacent readers, 30/160 eight true hues.')
    spacious()
if __name__=='__main__':main()
