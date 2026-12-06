"""Classify monotone 3+3 two-list blockers on K3,3 by literal assignment replay."""
import argparse,itertools,json,collections
from pathlib import Path

def bitset(X):return sum(1<<i for i in set(X))
def canonical(A,B,n):
    def change(X,p):return tuple(sorted(tuple(sorted((p[u],p[v]))) for u,v in X))
    return min(min((change(A,p),change(B,p)),(change(B,p),change(A,p))) for p in itertools.permutations(range(n)))

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();R=[];counts=collections.Counter()
    for n in range(3,7):
        U=tuple(itertools.combinations(range(n),2));G=(1<<n)-1
        L=[]
        for q in itertools.combinations(U,3):
            if bitset(v for e in q for v in e)!=G:continue
            V=bitset(t for t in range(1<<n) if all(t&bitset(e) for e in q))
            W=bitset(t for t in range(1<<n) if all((G^t)&bitset(e) for e in q))
            L.append((q,V,W))
        H=collections.Counter()
        for (A,V,_),(B,_,W) in itertools.product(L,repeat=2):
            counts[n]+=1
            if V&W:continue
            H[canonical(A,B,n)]+=1
        for (A,B),m in sorted(H.items()):R.append(dict(n=n,left=A,right=B,representatives=m))
        print(n,len(L),counts[n],len(H),sum(H.values()),flush=True)
    a.out.write_text(json.dumps(dict(rows=R,counts=dict(counts)),separators=(',',':'))+'\n')
if __name__=='__main__':main()
