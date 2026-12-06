"""Reproduce the four-label list-colouring atlas from its fixed old palette."""
import argparse,collections,itertools,json
from pathlib import Path
from check_pair import check,gzip_read,pack,sector_records

def rings(L,r):
    for F in L:
        for I in itertools.combinations(range(len(F)),r):
            A=I+(I[0]+len(F),)
            yield tuple(pack([F[t%len(F)] for t in range(i,j+1)])
                        for i,j in zip(A,A[1:]))

def group_partitions():
    for code in itertools.product(range(4),repeat=4):
        if code[0] or any(code[i]>max(code[:i])+1 for i in range(1,4)):continue
        yield tuple(tuple(i for i,x in enumerate(code) if x==j) for j in range(1+max(code)))

def main():
    p=argparse.ArgumentParser()
    p.add_argument('receipt',type=Path)
    p.add_argument('pair_certificate',type=Path)
    a=p.parse_args()
    prior=gzip_read(a.pair_certificate)
    check(prior)
    doc=json.loads(a.receipt.read_text());pal=doc['palette'];n=prior['root']['n']
    old={tuple(e) for j in (1,2) for e in prior['root'][f'edges_part{j}']}
    assert len(pal)==n and set(pal)<=set(range(9)) and all(pal[u]!=pal[v] for u,v in old)
    col=[sum(1<<i for i,t in enumerate(pal) if t==j) for j in range(9)]
    optcache={}
    def colours(m):
        if m not in optcache:optcache[m]=sum(1<<k for k,q in enumerate(col) if not m&q)
        return optcache[m]
    def has_sdr(M):
        assert M
        if all(x>=i+1 for i,x in enumerate(sorted(z.bit_count() for z in M))):return True
        for k in range(1,len(M)+1):
            for K in itertools.combinations(M,k):
                u=0
                for z in K:u|=z
                if u.bit_count()<k:return False
        return True
    all_sup=set()
    def fits(T,missing):
        K=(*T,missing)
        if K in all_sup:return
        all_sup.add(K)
        L=[colours(x) for x in T]
        if missing is not None:
            u,v=missing
            C=L[u]&L[v]
            # If the missing-diagonal endpoints get the same colour,
            # contract them to one list equal to their intersection.
            if C and has_sdr([C,*[L[z] for z in range(4) if z not in missing]]):return
        assert has_sdr(L),(T,missing,L)
    parts=list(group_partitions());assert len(parts)==15
    typ=lambda P:''.join(map(str,sorted(map(len,P))))
    total=collections.Counter()
    for oldr,q in zip(prior['rotations'],doc['rows'],strict=True):
        assert oldr['id']==q['id']
        F=[[f for f in A if len(f)==len(set(f)) and len(f)>=3] for A in oldr['faces']]
        Ring=[list(rings(Q,4)) for Q in F]
        option=[];weight=[]
        for L in F:
            W=[(k,list(sector_records([f])),list(rings([f],3))) for k,f in enumerate(L)]
            pair_counts=[len(y) for _,y,z in W];triple_counts=[len(z)*6 for _,y,z in W];m=len(L)
            A={1:[(i,(pack(f),)) for i,f in enumerate(L)],
               2:[(i,s) for i,B,C in W for s in B],
               3:[(i,t) for i,B,C in W for s in C for t in itertools.permutations(s)]}
            option.append(A)
            weight.append({'1111':m*(m-1)*(m-2)*(m-3),
                          '112':sum(pair_counts)*(m-1)*(m-2),
                          '22':sum(pair_counts)**2-sum(x*x for x in pair_counts),
                          '13':sum(triple_counts)*(m-1)})
        B=collections.Counter()
        for j in (0,1):
            W=weight[1-j];J=option[1-j];eligible={}
            caps={t:(1<<len(K))-1 for t,K in J.items()}
            def choices(t,i,old,need):
                key=(t,i,old,need)
                if key not in eligible:
                    # Byte packing avoids large, repeated arbitrary integers
                    # when constructing the projection masks.
                    R=bytearray((len(J[t])+7)//8)
                    for l,(_,V) in enumerate(J[t]):
                        if (old|V[i]).bit_count()>=need:R[l//8]|=1<<(l%8)
                    eligible[key]=int.from_bytes(R,'little')
                return eligible[key]
            for part in parts:
                t=typ(part)
                if t=='4':continue
                B[t+'-labelled']+=len(Ring[j])*2*W[t]
                for m1,m2 in ((0,2),(1,3)):
                    free=None if any(m1 in S and m2 in S for S in part) else (m1,m2)
                    low=[7 if free is not None and v in free else 6 for v in range(4)]
                    for A in Ring[j]:
                        pools=[]
                        for S in part:
                            t0=len(S);mask=caps[t0]
                            for s0,v in enumerate(S):
                                mask &= choices(t0,s0,A[v],low[v])
                                if not mask:break
                            if not mask:break
                            pool=[]
                            while mask:
                                bit=mask&-mask;mask-=bit
                                i,V=J[t0][bit.bit_length()-1]
                                pool.append((i,tuple(A[v]|x for v,x in zip(S,V))))
                            pools.append(pool)
                        if len(pools)<len(part):continue
                        for C in itertools.product(*pools):
                            if len({i for i,_ in C})!=len(part):continue
                            u=[0]*4
                            for S,(f,Z) in zip(part,C):
                                for v,w in zip(S,Z):u[v]=w
                            fits(tuple(u),free);B[t+'-high']+=1
        assert max(map(len,F[0]))+max(map(len,F[1]))+8+12<36
        B['4-labelled']=len(Ring[0])*len(Ring[1])*2*48
        assert +B==+collections.Counter(q['counts']),(q['id'],B,q)
        total.update(B)
    assert len(all_sup)==doc['distinct_supports']
    print('same inherited palette covers all',len(all_sup),'surviving ordered supports')
    print(dict(total))

if __name__=='__main__':main()
