"""Independent certificate replay for exact ten with two actually overlapping palette donors."""
import argparse,itertools as it,json
from pathlib import Path
from audit_asymmetric_apex import H11,e,color,planarity

def clique(A):
    return {e(u,v)for u,v in it.combinations(sorted(A),2)}
def check(z):
    q=z.get('target',z);n=q['n'];h=q['apex'];g=q['guard'];C=q['centres']
    D=[set(map(tuple,W))for W in q['donors']];E=set(map(tuple,q['edges']))
    P=[set(map(tuple,W))for W in q['literal_seed']];planarity(P,n);A=set.union(*P);assert A<=E
    V=[H11(W,h)for W in D];assert set.union(*D)<=A and V[0]&V[1]==set(q['actual_shared_donor_pair'])=={5,6}
    for c in C:
        assert any(all(e(u,c)in A or e(u,g)in A for u in W)for W in V)
    F={e(*f)for f in q['initial']};X={u for f in F for u in f}
    assert F==clique(X)and len(X)==8
    for (u,v),W,S in q['trace']:
        Q=set(W);W0=set(S);assert len(Q)==7 and Q.isdisjoint(X) and W0 and W0<Q
        F.remove(e(u,v));F|=clique(Q)|{e(u,a)for a in W0}|{e(v,a)for a in Q-W0};X|=Q
    assert F==set(map(tuple,q['frame'])) and F<=E
    assert e(h,g)in E and set(C)<=X and not {h,g}&X
    assert {e(h,u)for u in X} | {e(g,u)for u in X-set(C)}<=E
    if q['real_extra_frame_overlap'] is not None:
        assert q['real_extra_frame_overlap'] in X & (V[0]&V[1]) - {h}
    color(q['colouring10'],10,n,E)
    if 'quotient_map' in z:
        n0=z['n'];L=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];planarity(L,n0);M=z['quotient_map']
        assert len(M)==n0 and set(M)==set(range(n)) and M[:23]==list(range(23))
        assert all(P[j]<=L[j]for j in (0,1))
        E0=set.union(*L);assert {e(M[u],M[v])for u,v in E0}==E
        color(z['colouring9'],9,n0,E0)
        return n,len(E),n0,list(map(len,L))
    return n,len(E),list(map(len,P))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,check(json.loads(f.read_text())))
