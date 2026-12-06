"""Pack or replay a literal list of all feasible zero/one/two old-edge transfers."""
import argparse,collections,gzip,itertools,json,time
from pathlib import Path

def open_old(path):
    z=json.loads(gzip.decompress(Path(path).read_bytes()))
    p=z['root'];n=p['n']
    P=[set(map(tuple,p[f'edges_part{i}'])) for i in (1,2)]
    assert n==38 and len(P[0]|P[1])==193 and not P[0]&P[1]
    E=sorted(P[0]|P[1]);A={e:i for i,e in enumerate(E)}
    B=[sum(1<<A[e] for e in H) for H in P]
    valid={}
    for r in z['rows']:
        M=r['moves'];ind=tuple(sorted(A[tuple(e)] for j,e in M))
        assert len(ind)<=2 and all(tuple(e) in P[j] for j,e in M)
        assert len(ind)==len(set(ind)) and ind not in valid
        m=sum(1<<i for i in ind)
        assert isinstance(r['pages'],list) and len(r['pages'])==2
        H=[{tuple(e) for e in z['support_pages'][i]['edges']} for i in r['pages']]
        assert [sum(1<<A[e] for e in X) for X in H]==[b^m for b in B]
        valid[ind]=r['id']
    return n,E,B,valid

def each(m):
    yield ()
    yield from ((j,) for j in range(m))
    yield from itertools.combinations(range(m),2)

def bits(m):
    while m:
        b=m&-m;m-=b;yield b.bit_length()-1

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('pack','check'))
    p.add_argument('whole_star_archive',type=Path);p.add_argument('transfer_cuts',type=Path)
    p.add_argument('--seconds',type=float,default=42);a=p.parse_args()
    n,E,B,valid=open_old(a.whole_star_archive)
    T=time.monotonic()+a.seconds
    count=collections.Counter()
    if a.mode=='pack':
        from fast_planarity import check as fast
        cache=[[],[]]
    else:
        from check import subdivision
        z=json.loads(a.transfer_cuts.read_text())
        cache=z['page_obstruction_masks']
        assert all(len(H)==len(set(H)) for H in cache)
        assert len(cache)==2
        for H in cache:
            for W in H:
                assert type(W) is int and 0<W<1<<len(E)
                subdivision({E[j] for j in bits(W)})
    I={e:i for i,e in enumerate(E)}
    for M in each(len(E)):
        if M in valid:
            count['covered-planar-'+str(len(M))]+=1;continue
        X=sum(1<<j for j in M)
        present=(B[0]^X,B[1]^X)
        for j,page in enumerate(present):
            if any(W&page==W for W in cache[j]):break
        else:
            if a.mode=='check':raise ValueError(('uncertified transfer choice',M))
            if time.monotonic()>T:raise TimeoutError
            for j,page in enumerate(present):
                Q=[E[i] for i in bits(page)]
                b=fast(range(n),Q)
                if b:continue
                v,W=fast(range(n),Q,witness=True)
                assert not v
                K=sum(1<<I[e if e[0]<e[1] else (e[1],e[0])] for e in W)
                assert K&page==K
                cache[j].append(K);break
            else:raise ValueError(('omitted feasible transfer',M))
        count['certified-infeasible-'+str(len(M))]+=1
    if a.mode=='pack':
        a.transfer_cuts.write_text(json.dumps(dict(page_obstruction_masks=cache,counts=dict(count)),separators=(',',':'))+'\n')
    else:assert dict(count)==z['counts']
    print('complete source transfer scopes:',dict(count),'literal obstructions',list(map(len,cache)))
if __name__=='__main__':main()
