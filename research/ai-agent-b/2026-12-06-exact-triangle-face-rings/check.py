"""Replay the 3-new-vertex ring atlas by a single inherited palette and Hall."""
import argparse,collections,itertools,json
from pathlib import Path
from check_pair import check, gzip_read, pack, sector_records

def ring3(B):
    for F in B:
        for i,j,k in itertools.combinations(range(len(F)),3):
            yield (pack(F[i:j+1]),pack(F[j:k+1]),pack(F[k:]+F[:i+1]))

def main():
    p=argparse.ArgumentParser();p.add_argument('receipt',type=Path);p.add_argument('pair_certificate',type=Path)
    q=p.parse_args()
    prior=gzip_read(q.pair_certificate)
    check(prior)
    r=json.loads(q.receipt.read_text())
    A=prior['rotations'];n=prior['root']['n']
    old=r['palette']
    E=set(tuple(e) for j in (1,2) for e in prior['root'][f'edges_part{j}'])
    assert len(old)==n and set(old)<=set(range(9))
    assert all(old[u]!=old[v] for u,v in E)
    old_colour_masks=[sum(1<<i for i,c in enumerate(old) if c==j) for j in range(9)]
    known=set();total=collections.Counter()
    def check_hall(W):
        if W in known:return
        known.add(W)
        opts=[sum(1<<k for k,h in enumerate(old_colour_masks) if not (u&h)) for u in W]
        assert len(opts)==3 and all(opts)
        assert all((x|y).bit_count()>=2 for x,y in itertools.combinations(opts,2))
        assert (opts[0]|opts[1]|opts[2]).bit_count()>=3
    for x,y in zip(A,r['rows'],strict=True):
        assert x['id']==y['id']
        F=[[f for f in L if len(f)==len(set(f)) and len(f)>=3] for L in x['faces']]
        M=[list(map(pack,B)) for B in F]
        R=[list(ring3(B)) for B in F]
        H=[[(i,u,v) for i,f in enumerate(L) for u,v in sector_records([f])] for L in F]
        C=collections.Counter()
        for j in (0,1):
            masks=M[1-j];m=len(masks)
            C['three-stars-labels']+=len(R[j])*m*(m-1)*(m-2)
            C['mixed-arcs-labels']+=len(R[j])*len(H[1-j])*3*(m-1)
            for X in R[j]:
                eligible=[{i for i,z in enumerate(masks) if (u|z).bit_count()>=7} for u in X]
                for I in itertools.product(*eligible):
                    if len(set(I))!=3:continue
                    C['three-stars-high']+=1
                    check_hall(tuple(u|masks[i] for i,u in zip(I,X)))
                for singleton in range(3):
                    i,jj=[v for v in range(3) if v!=singleton]
                    for f,u,v in H[1-j]:
                        a=X[i]|u;b=X[jj]|v
                        if min(a.bit_count(),b.bit_count())<7:continue
                        for k in eligible[singleton]-{f}:
                            V=list(X)
                            V[i]=a;V[jj]=b;V[singleton]|=masks[k]
                            check_hall(tuple(V))
                            C['mixed-arcs-high']+=1
        C['dual-rings-labels']=len(R[0])*len(R[1])*6
        assert max(map(len,F[0]))+max(map(len,F[1]))+6<21
        assert +C==+collections.Counter(y['counts']),(x['id'],C,y)
        total.update(C)
    assert len(known)==r['distinct_supports']
    print('one inherited root palette extends to all',len(known),'high-degree labelled supports',dict(total))

if __name__=='__main__':main()
