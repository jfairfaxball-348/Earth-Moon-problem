"""Check the physical 2-of-3 host and its three competing two-flag gates."""
import itertools as it
import json
import runpy
from pathlib import Path
p=Path(__file__).resolve().parent
t=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[t[v]for v in ('uv','edges','rotation','colour')]

def verify_host(P,S,M=None):
    if M is None:M=list(range(11))
    assert set(M)==set(range(11))
    A=[edges(W,len(M))for W in P];assert not A[0]&A[1]
    for W in A:rotation(len(M),W)
    assert len(S)==3 and len(set().union(*map(set,S)))==6
    H=set(it.combinations(range(11),2))-set(S)
    assert {edge(M[u],M[v])for u,v in A[0]|A[1]}==H
    # Only the three omitted pairs could share a hue. A nine-colouring
    # of eleven labels has at least two such equalities.
    return H

f=p/'host.json'
if f.exists():
    z=json.loads(f.read_text());verify_host(z['pages'],[tuple(e)for e in z['flag_pairs']],z.get('quotient_map'))
    print('Verified literal host lift; the eleven-label quotient needs two equal flags in nine colours.')
f=p/'control.json'
if f.exists():
    z=json.loads(f.read_text());n=z['n'];q=z['target'];N=q['n'];S=[tuple(e)for e in q['names']]
    H=verify_host(q['host_pages'],S,q.get('host_quotient_map'));V=set(range(11));seen=set()
    for w in q['attachments']:
        i,j=w['a'],w['b'];assert 0<=i<j<3;seen.add((i,j))
        P=[edges(W,12)for W in w['pages']];assert not P[0]&P[1]
        D=P[0]|P[1];A=[tuple(a0)for a0 in w['ports']]
        assert len(A)==2 and len(set().union(*map(set,A)))==4
        for W in P:rotation(12,W)
        I={u:u for u in range(12)}
        for u,v in A:I[v]=u
        assert {edge(I[u],I[v])for u,v in D}==set(it.combinations(sorted(set(I.values())),2))
        J={int(u):v for u,v in w['port_map'].items()}
        assert len(J)==12 and len(set(J.values()))==12
        assert {J[u]for u in A[0]}==set(S[i]) and {J[u]for u in A[1]}==set(S[j])
        assert V&set(J.values())==set(S[i])|set(S[j])
        V|=set(J.values());H|={edge(J[u],J[v])for u,v in D}
    assert seen==set(it.combinations(range(3),2)) and V==set(range(N))
    F=edges(q['edges'],N);assert H==F
    # Any pair of equal flags yields a literal K10 in the corresponding
    # contracted local gate. Host demand cannot be met with nine hues.
    colour(q['colouring10'],N,10,F)
    P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    E=P[0]|P[1];M=z['quotient_map'];assert set(M)==V and {edge(M[u],M[v])for u,v in E}==F
    colour(z['colouring9'],n,9,E)
    print('Verified physical threshold crown:',n,len(E),list(map(len,P)),'exact ten quotient',N,len(F))
