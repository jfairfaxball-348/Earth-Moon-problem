"""Old rotation and lower Euler-deficit replay for an added odd cycle."""
import argparse,collections,gzip,json
from pathlib import Path

def check_rotation(n,E,F):
    assert all(len(L)>=3 for L in F)
    A=[{} for _ in range(n)]
    for R in F:
        for k,u in enumerate(R):
            v,w=R[k-1],R[(k+1)%len(R)]
            assert 0<=u<n and v not in A[u]
            A[u][v]=w
    assert {(u,v) for u,Q in enumerate(A) for v in Q}=={q for u,v in E for q in ((u,v),(v,u))}
    for Q in A:
        assert Q and set(Q)==set(Q.values())
        x=min(Q);S={x};y=Q[x]
        while y not in S:S.add(y);y=Q[y]
        assert y==x and S==Q.keys()
    S={0};Q=[0]
    for x in Q:
        for y in A[x].keys()-S:S.add(y);Q.append(y)
    assert len(S)==n and n-len(E)+len(F)==2

def main():
    p=argparse.ArgumentParser();p.add_argument('old_atlas');p.add_argument('old_palette');a=p.parse_args()
    z=json.loads(gzip.decompress(Path(a.old_atlas).read_bytes()));n=z['root']['n']
    P=[set(map(tuple,z['root'][f'edges_part{i}'])) for i in (1,2)]
    U=set.union(*P);s=6*n-12-len(U);assert n==38 and len(U)==193 and s==23 and not P[0]&P[1]
    cfg=json.loads(Path(a.old_palette).read_text());Q=cfg['entries']
    assert len(Q)==1 and Q[0]['id']=='global' and Q[0]['k']==2 and Q[0]['scopes']==list(range(163))
    C=Q[0]['palette'];assert len(C)==n and set(C)<=set(range(9)) and all(C[u]!=C[v] for u,v in U)
    def cf(F):
        S=0
        for u in F:S|=1<<C[u]
        return S
    totals=collections.Counter();byrow=set();ref={}
    for q in z['rotations']:
        i=q['id'];assert i not in byrow and 0<=i<163;byrow.add(i)
        B=[G.copy() for G in P]
        for j,e0 in q['moves']:
            e=tuple(e0);assert j in (0,1);B[j].remove(e);B[1-j].add(e)
        assert B[0]|B[1]==U and not B[0]&B[1]
        faces=q['faces']
        for E,F in zip(B,faces):check_rotation(n,E,F)
        assert all((u|v).bit_count()<=7 for u in map(cf,faces[0]) for v in map(cf,faces[1]))
        D=[sorted((len(f)-3 for f in G if len(f)>3),reverse=True) for G in faces]
        assert sum(map(sum,D))==23 and sum(map(len,D))>=13 and min(map(len,D))>=5
        for r in (3,5,7,9,11):
            for e0 in range(r+1):
                # A monochromatic-page cycle has one component, not zero;
                # otherwise every page-induced cycle fragment is a forest.
                c0=max(1,r-e0);c1=max(1,e0)
                unmet=sum(D[0][c0:])+sum(D[1][c1:])
                totals[r,'cases']+=1
                if unmet>s-2*r:totals[r,'closed']+=1
                if not i:ref.setdefault(r,[]).append(unmet)
    assert byrow==set(range(163))
    assert [totals[r,'closed'] for r in (3,5,7,9,11)]==[0,0,295,1314,1956]
    print('r, excluded, tested:',[(r,totals[r,'closed'],totals[r,'cases']) for r in (3,5,7,9,11)])
    print('reference deficits by edge count',ref)
if __name__=='__main__':main()
