"""Determine possible colour obstructions after seven new labels on the 12-control."""
import argparse,collections,itertools,json
from pathlib import Path

def ed(u,v):return tuple(sorted((u,v)))
def main():
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    Z=json.loads(a.input.read_text());E={tuple(x) for k in (1,2) for x in Z[f'edges_part{k}']}
    N=12;assert len(E)==59 and Z['n']==N
    V=list(range(N));V.sort(key=lambda u:(-sum(u in e for e in E),u));A=[-1]*N;P=[]
    def gen(i,h):
        if i==N:
            assert h==9;P.append(tuple(A));return
        u=V[i];ban={A[v] for v in V[:i] if ed(u,v) in E}
        for j in range(min(h+1,9)):
            if j in ban:continue
            A[u]=j;gen(i+1,max(h,j+1))
    gen(0,0);assert len(P)==6
    def sig(W):return tuple(sum(1<<i for i in {c[u] for u in W}) for c in P)
    M=collections.defaultdict(list)
    for W in itertools.combinations(range(N),3):
        Q=sig(W)
        if all(u.bit_count()==3 for u in Q):M[Q].append(W)
    S=collections.Counter();R=[]
    for Q,T in M.items():
        H=T+[W for W in itertools.combinations(range(N),4)
             if all(x&y==x for x,y in zip(Q,sig(W)))]
        def C(W):
            return tuple(U for j in range(1,len(W)+1) for U in itertools.combinations(W,j)
                         if all(ed(u,v) in E for u,v in itertools.combinations(U,2)))
        L=list(map(C,H));cnt=collections.Counter();choose=[]
        def rec(i,k,limit):
            S['nodes']+=1
            if k==0:
                R.append(tuple(H[j] for j in choose));return True
            for j in range(i,len(H)):
                if k*len(H[j])>limit:break
                if any(cnt[U]+len(U)>=8 for U in L[j]):continue
                cnt.update(L[j]);choose.append(j)
                if rec(j,k-1,limit-len(H[j])):return True
                choose.pop();cnt.subtract(L[j])
            return False
        b=rec(0,7,22);S['open' if b else 'closed']+=1
    a.out.parent.mkdir(exist_ok=True,parents=True)
    a.out.write_text(json.dumps(dict(counts=dict(S),palettes=P,rows=R)))
    print(dict(S),len(R))
if __name__=='__main__':main()
