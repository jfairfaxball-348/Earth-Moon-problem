"""Verify labelled deletion scopes, testable nine-colour certificates and the unique core."""
import gzip,itertools as it,json
from pathlib import Path
D=Path(__file__).resolve().parent
def parse(p):return json.loads(gzip.decompress(p.read_bytes()))
def check():
    R=parse(D/'evidence.json.gz')
    P={x['id']:x for x in parse(D.parent/'2026-12-05-order32-peeled-cores'/'evidence.json.gz')['cores']}
    A=parse(D.parent/'2026-12-05-peeled-core0-one-edge-trim'/'evidence.json.gz')['graph']
    H=json.loads((D.parent/'2026-12-05-open-trim-exchange-frontier'/'two-edge-trim.json').read_text())
    Q=[P[0]['core'],A,P[1]['core'],H]
    S=[{tuple(e) for e in h['edges']} for h in Q]
    U={(2,25),(2,27)}
    assert S[0]-S[1]=={(2,25)} and S[0]-S[2]=={(2,27)}
    assert S[1]|S[2]==S[0] and S[1]&S[2]==S[3]==S[0]-U
    n=H['n'];assert n==32
    for h,E in zip(Q,S):
        c=h['ten_certificate'];assert len(c)==n
        assert all(0<=k<10 for k in c) and all(0<=u<v<n and c[u]!=c[v] for u,v in E)
    M=H['markers'];C=H['mark_capacities'];E=S[3];q=H['alpha_upper'];assert q==4
    assert set(it.combinations(sorted(M),2))<=E
    N=[((1<<n)-1)^(1<<u) for u in range(n)]
    for u,v in E:N[u]^=1<<v;N[v]^=1<<u
    def independent_exists(B,k):
        if k==0:return True
        while B.bit_count()>=k:
            b=B&-B;B^=b
            if independent_exists(B&N[b.bit_length()-1],k-1):return True
        return False
    assert not independent_exists((1<<n)-1,q+1)
    assert all(not independent_exists(N[u],s) for u,s in zip(M,C))
    assert n>9*q-sum(q-s for s in C)
    for k in range(4):
        w=R['deletion_tables'][k]
        seen=set();E=S[k]
        for e,c in w:
            e=tuple(e);assert e in E and e not in seen
            assert len(c)==n and all(0<=i<9 for i in c)
            assert c[e[0]]==c[e[1]] and all(c[u]!=c[v] for u,v in E-{e})
            seen.add(e)
        assert seen==S[3] and len(seen)==177
    Z=P[0];b=Z['parent'];G={tuple(e) for e in b['edges']};Q=Z['core']
    X=set(range(b['n']))
    for v,A in Q['deletion_steps']:
        assert v in X
        W=sorted(x for x in X-{v} if tuple(sorted((x,v))) in G)
        assert W==A and len(W)<=8
        X.remove(v)
    L=Q['source_labels'];assert L==sorted(X)
    z={u:i for i,u in enumerate(L)}
    assert {tuple(sorted((z[u],z[v]))) for u,v in G if u in X and v in X}==S[0]
    print('CHECKED four labelled graphs, 708 deletion colourings, unique exact-ten core and degree-eight parent peel')
if __name__=='__main__':check()
