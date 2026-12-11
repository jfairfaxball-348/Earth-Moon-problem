"""Independent standard-library replay of the real paired shield atlas."""
import json,itertools as I
from pathlib import Path
from rotation_replay import edge as E,verify_pages
def col(F,w,n,k):
    assert len(w)==n and len(set(w))<=k and all(w[a]!=w[b]for a,b in F)
def reach(P,u,remove):
    S={u};to=[u]
    for w in to:
        for a,b in P:
            if w in (a,b):
                v=a+b-w
                if v not in S|remove:S.add(v);to.append(v)
    return S
def arm(F,old,ports,res):
    V=set(old);C={s for s in V if all(E(s,t)in F for t in V-{s})}
    R=V-C
    assert len(V)==11 and len(C)==6 and len(R)==5
    assert all(sum(E(s,t)in F for t in R-{s})==2 for s in R)
    p,q=ports;r,s=res
    assert E(p,q)not in F and E(r,s)in F
    assert all(E(t,z)in F for t in ports for z in res)
    assert all(E(p,t)in F or E(q,t)in F for t in V)
def main():
    Z=json.loads(Path(__file__).with_name('certificate.json').read_text());d=Z['shield'];F=verify_pages(d)
    p,q=d['ports'];r,s=d['reserves']
    arm(F,range(11),[p,q],[r,s]);col(F,d['word9'],13,9)
    assert list(map(len,d['pages']))==[32,31]
    assert all(q not in reach(P,p,{r,s})for P in d['pages'])
    B=Z['paired'];G=verify_pages(B);n=B['n'];m={int(a):b for a,b in B['copy'].items()}
    assert [m[r],m[s]] in ([r,s],[s,r])
    assert set(m.values())&set(range(13))=={r,s}
    P={(p,m[p]),(q,m[q])};Q={(p,m[q]),(q,m[p])}
    P={E(*e)for e in P};Q=sorted(E(*e)for e in Q)
    assert {tuple(e)for e in B['compares']}==P
    assert G==F|{E(m[u],m[v])for u,v in F}|P
    assert (n,list(map(len,B['pages'])))==(24,[64,63])
    arm(G,range(11),[p,q],[r,s])
    arm(G,[m[v]for v in range(11)],[m[p],m[q]],[r,s])
    W=Z['words']
    assert {int(i)for i in W}=={0,1,2,3}
    for key,w in W.items():
        col(G,w,n,9);assert int(key)==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(Q))
    # Each native shield distinguishes its tips, and its two reserve colours
    # are excluded at both tips by literal edges. The two straight crosses
    # are literal. Thus every remaining possible equality is one of Q.
    print('real 24/127 with two shared reserves: exact opposite-tip equality masks 0,1,2,3')
    R=set(B['frame']);assert R=={r,s,p,q,m[p],m[q]}
    for label,counts in [('single',(25,133)),('adjacent',(26,139))]:
        d=Z[label];n=d['n'];J=verify_pages(d)
        assert (n,len(J))==counts and {e for e in J if max(e)<24}==G
        assert all(len(w)==n for w in d['witness_modes'].values())
        if label=='single':
            assert {v for v in R if E(v,24)in J}==R
            assert set(d['witness_modes'])=={str(i)for i in range(4)}
            v=None
        else:
            S={v for v in R if E(v,24)in J}
            assert len(S)==5 and {v for v in R if E(v,25)in J}==R and E(24,25)in J
            v,=R-S
            assert v in set(B['roles'])
            mask=next(i for i,e in enumerate(Q)if v in e)
            expected={str(j)+'0' for j in range(4)}|{str(j)+'1' for j in range(4)if not(j>>mask&1)}
            assert set(d['witness_modes'])==expected
        for k,w in d['witness_modes'].items():
            col(J,w,n,9)
            assert int(k[0])==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(Q))
            if v is not None:
                assert int(k[1])==(w[24]==w[v])
                assert w[25] not in {w[u]for u in R}|{w[24]}
        print('real',label,counts,'receiver, exact flags',sorted(d['witness_modes']))
    for z in Z['single_body']:
        P=verify_pages(z);V=set(range(11));assert z['n']==15 and len(P)==72
        C={i for i in V if all(E(i,j)in P for j in V-{i})};R=V-C
        assert len(C)==6 and len(R)==5 and all(sum(E(i,j)in P for j in R-{i})==2 for i in R)
        K=[tuple(k)for k in z['pairs']];S=list(I.combinations(range(11,15),2))
        assert K and all(e in S for e in K) and all(e not in P for e in S)
        for a,b in K:
            assert all(E(v,a)in P or E(v,b)in P for v in V)
        masks=set()
        for w in I.product(range(4),repeat=4):
            if any(w[a-11]==w[b-11]for a,b in K):continue
            masks.add(''.join(str(int(w[a-11]==w[b-11]))for a,b in S))
        assert masks==set(z['boundary'])
        for k,w in z['boundary'].items():
            col(P,w,15,9);assert k==''.join(str(int(w[a]==w[b]))for a,b in S)
        print('one actual 15/72 body imposes',len(K),'inequalities; exact',len(masks),'boundary partitions')
    c=Z['paid_rim'];B=verify_pages(c);assert c['n']==10 and len(B)==42
    a,b,x,u=c['roles'];T=Z['diagnostic'];S={a,b,x,u};R=set(range(10))-S
    z=next(d for d in Z['single_body']if len(d['pairs'])==4)
    m={int(k):v for k,v in T['map'].items()}
    assert set(m[i]for i in range(11,15))==S and set(m[i]for i in range(11))==set(range(10,21))
    V={E(m[v],m[w])for p in z['pages']for v,w in p}
    virtual={E(m[v],m[w])for v,w in z['pairs']}
    H={tuple(e)for e in T['edges']}
    assert H==B-{E(b,x)}|V and T['n']==21 and len(H)==113
    assert {e for e in H if set(e)<=S}=={E(a,b),E(x,u)}
    assert not any(set(e)&R and set(e)&set(range(10,21))for e in H)
    assert H&set(I.combinations(range(10),2))|virtual==set(I.combinations(range(10),2))
    col(H,T['word10'],21,10)
    print('abstract exact-ten 21/113; forest interface excludes simultaneous planar pages')
if __name__=='__main__':main()
