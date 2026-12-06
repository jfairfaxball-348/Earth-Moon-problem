"""Independent replay of the terminal-different cover on the local left piece."""
import argparse,gzip,itertools,json,collections,subprocess
from pathlib import Path

def read(p):return json.loads(Path(p).read_text())
def subseqs(n,k):return itertools.combinations(range(n),k)
def colourset(V,c):return frozenset(c[u] for u in V)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('evidence');ap.add_argument('old_root');ap.add_argument('--pair-checker');a=ap.parse_args()
    z=read(a.evidence);R=z['root'];n=R['n'];B=tuple(R['old_labels']);K=set(map(tuple,R['edges']));t,u=R['ports']
    assert n==19 and B==tuple(sorted(set(B))) and len(B)==19 and K
    root=json.loads(gzip.decompress(Path(a.old_root).read_bytes()))['root']
    assert root['n']==38 and (B[t],B[u])==(7,8)
    I={v:i for i,v in enumerate(B)}
    E={tuple(e) for j in (1,2) for e in root[f'edges_part{j}']}
    C={(I[x],I[y]) for x,y in E if x in I and y in I}
    assert C==K and len(C)==95 and (t,u) not in C
    P=z['palettes'];assert len(P)==len({tuple(c) for c in P}) and P
    assert all(len(c)==n and set(c)<=set(range(9)) and c[t]!=c[u] and all(c[x]!=c[y] for x,y in K) for c in P)
    mode=set(z['verified_orders'])
    if 1 in mode:
        count=0
        for A in subseqs(n,13):
            assert any(len(colourset(A,c))<9 for c in P)
            count+=1
        print('one-apex 13-supports',count,flush=True)
    if 3 in mode:
        count=0;F=collections.defaultdict(list)
        for A in subseqs(n,7):
            q=tuple(colourset(A,c) for c in P)
            if all(len(x)==7 for x in q):F[q].append(frozenset(A))
        S=[frozenset(A) for A in subseqs(n,6) if all(e in K for e in itertools.combinations(A,2))]
        W=list(subseqs(n,8))
        for A in W:
            assert any(len(colourset(A,c))<8 for c in P)
        for q,X in F.items():
            for A,B in itertools.combinations_with_replacement(X,2):
                C6=[Z for Z in S if Z<=A&B]
                for C in X:
                    assert any(Z<=C for Z in C6);count+=1
                for C in W:
                    if any(Z.issubset(C) for Z in C6):continue
                    assert not all(Q<=colourset(C,c) for Q,c in zip(q,P))
        print('triangle signatures',len(F),'retained masks',sum(map(len,F.values())),'equal-signature uniform triples',count,flush=True)
    if 2 in mode:
        assert a.pair_checker
        data=f'{n} {len(P)}\n'+'\n'.join(' '.join(map(str,c)) for c in P)+'\n'
        q=subprocess.run([a.pair_checker],input=data,text=True,check=True,capture_output=True)
        assert [s.split()[0] for s in q.stdout.splitlines()]==['closed']*3
        print(q.stdout,end='')
    assert mode and mode<={1,2,3}
if __name__=='__main__':main()
