"""Pure Python verifier for inherited old-list sizes; no colour solver."""
import argparse,collections,gzip,json
from pathlib import Path

def run():
    p=argparse.ArgumentParser()
    p.add_argument('certificate');p.add_argument('atlas');a=p.parse_args()
    z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()))
    c=json.loads(Path(a.certificate).read_text())
    n=z['root']['n'];E={tuple(e) for i in (1,2) for e in z['root'][f'edges_part{i}']}
    assert n==38 and len(E)==193
    def face_mask(f):
        m=0
        for u in f:m|=1<<u
        return m
    if c['kind']=='fixed':
        DS={r['id']:[set(face_mask(f) for f in H) for H in r['faces']] for r in z['rotations']}
    else:
        assert c['kind']=='all'
        DS={r['id']:[set(z['support_pages'][i]['support_masks']) for i in r['pages']] for r in z['rows']}
    done=set();tot=collections.Counter();closure={}
    for q in c['entries']:
        assert q['state']=='palette'
        i,k=q['id'],q['k'];P=q['palette']
        assert type(k)==int and 1<=k<=9 and (i,k) not in done
        done.add((i,k))
        assert len(P)==n and all(type(x)==int and 0<=x<9 for x in P) and all(P[u]!=P[v] for u,v in E)
        C=[sum(1<<v for v,x in enumerate(P) if x==j) for j in range(9)]
        def colours(m):
            assert type(m)==int and 0<=m<1<<n
            return sum(1<<j for j,B in enumerate(C) if m&B)
        T=set(q.get('scopes',[]))
        if i=='global':assert T and T<=DS.keys()
        else:assert i in DS and not T;T={i}
        for t in T:
            A,B=[{colours(u) for u in M} for M in DS[t]]
            assert min(9-(u|v).bit_count() for u in A for v in B)>=k,(i,t,k)
            closure[t]=max(k,closure.get(t,0))
        tot[k]+=len(T)
    print('palette rows',len(done),'certified maximum list minima',dict(collections.Counter(closure.values())),'entries by list size',dict(tot))
if __name__=='__main__':run()
