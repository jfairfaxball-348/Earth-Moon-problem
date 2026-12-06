"""Literal six-signature replay for a new complete block of order four."""
import argparse,collections,itertools,gzip,json
from pathlib import Path
def run():
    p=argparse.ArgumentParser()
    p.add_argument('evidence');p.add_argument('old_root');a=p.parse_args()
    z=json.loads(Path(a.evidence).read_text());R=z['root'];n=R['n'];B=tuple(R['old_labels'])
    t,u=R['ports'];E={tuple(e) for e in R['edges']};root=json.loads(gzip.decompress(Path(a.old_root).read_bytes()))['root']
    I={v:i for i,v in enumerate(B)}
    assert n==19 and len(B)==len(I)==n and (B[t],B[u])==(7,8)
    assert E=={(I[x],I[y]) for j in (1,2) for x,y in root[f'edges_part{j}'] if x in I and y in I}
    assert len(E)==95 and (t,u) not in E
    P=z['palettes'];assert P and all(len(c)==n and set(c)<=set(range(9)) and c[t]!=c[u] and all(c[x]!=c[y] for x,y in E) for c in P)
    K=[frozenset(A) for A in itertools.combinations(range(n),5) if all(e in E for e in itertools.combinations(A,2))]
    F=collections.defaultdict(list)
    for A in itertools.combinations(range(n),6):
        q=[]
        for c in P:
            C=frozenset(c[u] for u in A)
            if len(C)!=6:break
            q.append(C)
        else:F[tuple(q)].append(frozenset(A))
    H=list(itertools.combinations(range(n),7));S=collections.Counter()
    for q,V in F.items():
        for A,B,C in itertools.combinations_with_replacement(V,3):
            K0=[k for k in K if k<=A&B&C]
            for U in V:
                assert any(k<=U for k in K0)
                S['6,6,6,6']+=1
            for U in H:
                if not all(T.issubset(c[u] for u in U) for c,T in zip(P,q)):continue
                assert any(k.issubset(U) for k in K0)
                S['6,6,6,7']+=1
    print('native-free replay:',len(F),'signature groups;',sum(map(len,F.values())),'light supports;',dict(S))
if __name__=='__main__':run()
