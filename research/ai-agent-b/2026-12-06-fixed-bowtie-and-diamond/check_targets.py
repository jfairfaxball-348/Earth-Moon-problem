"""Recompute the complete list of geometrically plausible bowtie target pairs."""
import argparse,collections,functools,gzip,itertools,json,time
from pathlib import Path
from palette_face_occupancy import tables
from two_hub_rectangle_occupancy import run
E=((0,1),(0,2),(1,2),(0,3),(0,4),(3,4))
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()) if p.endswith('.gz') else Path(p).read_text())
def reps():
    ix={e:i for i,e in enumerate(E)};H=[]
    for P in itertools.permutations(range(1,5)):
        Z=(0,)+P;Q=tuple(tuple(sorted((Z[u],Z[v]))) for u,v in E)
        if set(Q)==set(E):H.append(tuple(ix[e] for e in Q))
    assert len(H)==8
    return sorted({min(tuple(w[k] for k in f) for f in H) for w in itertools.product((0,1),repeat=6)})
@functools.lru_cache(None)
def struct(word):
    P=[];J=[]
    for j in (0,1):
        D=list(range(5));off=len(P)
        for (u,v),q in zip(E,word):
            if q==j:
                a,b=D[u],D[v];D=[a if x==b else x for x in D]
        R=[frozenset(i for i,t in enumerate(D) if t==p) for p in sorted(set(D))]
        P+=R;J.append(tuple(next(off+i for i,Q in enumerate(R) if v in Q) for v in range(5)))
    a=len(set(J[0]));b=len(set(J[1]))
    assert a+b==len(P)
    return a,b,tuple(P),tuple(zip(*J,strict=True))
def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate','receipt'):p.add_argument(k)
    p.add_argument('--seconds',type=float,default=620);p.add_argument('--first',type=int,default=0);a=p.parse_args()
    Z=read(a.atlas);c=read(a.palette)['entries'][0]['palette'];A={d['id']:d['palette'] for d in read(a.alternate)}
    G=Z['root']['edges_part1']+Z['root']['edges_part2'];R=read(a.receipt);W=reps()
    assert sorted(map(tuple,R['pages']))==W and len(R['rows'])==len(Z['rotations'])==163
    T=time.monotonic()+a.seconds;C=collections.Counter();K=collections.Counter();cache={}
    for R0,(i,rows) in zip(Z['rotations'],R['rows'],strict=True):
        assert R0['id']==i and sorted(tuple(w) for w,s,*q in rows)==W
        if i<a.first:continue
        p0=A.get(i,c);assert all(p0[u]!=p0[v] for u,v in G)
        D=tables(R0['faces'],p0);L=sorted({x|y for x,y in itertools.product(*D)});assert all(m.bit_count()<=7 for m in L)
        H=[m for m in L if m.bit_count()==7]
        key0=tuple(tuple(sorted(V.items())) for V in D)
        for w,s,*r in rows:
            assert time.monotonic()<T
            Q0=struct(tuple(w));B,F,P,J=Q0;rows0=[]
            cap=sum(sum(sorted((x for q in D[j].values() for x in q),reverse=True)[:k]) for j,k in enumerate((B,F)))
            if cap>=9:
                shared=any(J[u]==J[v] for u in (1,2) for v in (3,4))
                for x,y in (zip(H,H) if shared else itertools.product(H,repeat=2)):
                    need=4+(x&y).bit_count()
                    if cap<need:continue
                    key=(key0,tuple(w),x,y)
                    z=cache.get(key)
                    if z is None:
                        z0=run(D,Q0,(x&y,x,x,y,y),(False,True,True,True,True),need,T,K)
                        z=z0 is not None and z0 is not False
                        if len(cache)<240000:cache[key]=z
                    if z:rows0.append((x,y))
            exp=sorted((x,y) for x,y,*_ in r[0]) if s=='compatible' else []
            assert sorted(rows0)==exp,(i,w,rows0,exp)
            C['scopes']+=1;C['compatible-scopes']+=bool(rows0);C['targets']+=len(rows0)
        if i%20==0:print(i,dict(C),flush=True)
    assert C['scopes']==21*(163-a.first)
    print('final',a.first,dict(C),flush=True)
if __name__=='__main__':main()
