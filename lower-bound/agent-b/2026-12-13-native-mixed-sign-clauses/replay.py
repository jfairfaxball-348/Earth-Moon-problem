"""Independent verifier for an actual sparse sign torso and its mixed clauses."""
import base64,gzip,json
from itertools import combinations
from pathlib import Path
from rotcheck import e,planar_rotation

def pages(d):
    q=[set(map(tuple,p)) for p in d['pages']]
    assert len(q)==2 and not q[0]&q[1]
    assert all(0<=u<v<d['n'] for u,v in q[0]|q[1])
    for p,r in zip(q,d['rot']):planar_rotation(d['n'],p,r)
    return q

def word(w,F,n):
    assert len(w)==n and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v] for u,v in F)

def match(w,flags):
    return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(flags))

def word_table(d,F,L,required):
    C=d['modes'];assert {int(t)for t in C}==required
    for t,w in C.items():word(w,F,d['n']);assert match(w,L)==int(t)

def K(V):return set(combinations(sorted(V),2))
def cover(F,V,U):return all(any(e(u,v)in F for v in U)for u in V)

def verify_nine_join(F,V):
    # Independent order-eleven proof: a K6 joined to a five-cycle.
    F=F&K(V)
    H={u for u in V if sum(u in f for f in F)==10};S=set(V)-H
    assert len(H)==6 and len(S)==5 and len(F)==50
    assert all(sum(u in f for f in F&K(S))==2 for u in S)
    assert K(V)-K(S)<=F

def signed_base(z,compact=True):
    Q=pages(z);F=set.union(*Q);U=[set(p)for p in z['flags']]
    assert len(U)==3 and all(len(p)==2 for p in U) and len(set.union(*U))==6
    C=z.get('source',z);S=[i['source']['armed_mode']for i in C['sources']]
    assert S.count('equal-only')==2 and S.count('different-only')==1
    if compact:
        assert z['n']==33 and list(map(len,Q))==[74,75]
        V=list(map(set,z['proof_cores']))
        D=z['source_labels'];assert len(set(D))==len(D)==z['n']
        assert all({e(D[u],D[v])for u,v in q}<=source for q,source in zip(Q,pages(C)))
    else:
        V=[set(M[:11])for M in C['maps']]
        assert z['n']==39 and list(map(len,Q))==[105,105]
    for i,(s,v) in enumerate(zip(S,V)):
        b0,b1=U[i],U[(i+1)%3]
        assert not set.union(*U)&v
        if s=='equal-only':
            if not compact:
                v=next(set(k)for k in combinations(sorted(v),8)if K(k)<=F and all(cover(F,k,u)for u in (b0,b1)))
            assert len(v)==8 and K(v)<=F and all(cover(F,v,u)for u in (b0,b1))
        else:
            assert len(v)==11
            verify_nine_join(F,v)
            assert cover(F,v,b0|b1)
    # If all pairs match, each 8-clique forces its two pair hues equal
    # and the 9-join forces its two pair hues distinct: contradiction.
    for t,w in z.get('modes',z.get('word_by_mask')).items():
        word(w,F,z['n']);assert match(w,z['flags'])==int(t)
    assert set(map(int,z.get('modes',z.get('word_by_mask'))))==set(range(7))
    return Q

def orbit(z,A,AW,B):
    Q=pages(z); F=set.union(*Q); n=z['n']; j=z['mounts']
    assert 1<=j<=3 and n==B['n']+8*j
    J=pages(A); H=[set(p)for p in A['flags']]
    assert A['n']==10 and sum(map(len,H))==6 and len(set.union(*H))==6
    assert set.union(*J)==K(range(10))-{tuple(p)for p in A['flags']}
    assert A['flags'][2]==[8,9]
    assert all(t not in g for t,h in [(8,1),(9,0)] for g in J[h])
    word_table(dict(A,modes=AW),set.union(*J),A['flags'],set(range(1,8)))
    S=[p.copy()for p in B['P']]
    L=[tuple(p)for p in B['flags'][j:]]; N=set(range(B['n']))
    assert len(z['maps'])==j
    for h,m in enumerate(z['maps']):
        assert len(m)==len(set(m))==A['n']
        assert set(m)&N==set(B['flags'][h])==set(m[8:10])
        assert {e(m[u],m[v])for u,v in set.union(*J)}.isdisjoint(set.union(*S))
        for k,p in enumerate(J):S[k]|={e(m[u],m[v])for u,v in p}
        L.extend(e(m[u],m[v])for u,v in A['flags'][:2]);N.update(m)
    assert N==set(range(n)) and Q==S and L==list(map(tuple,z['flags']))
    # In the single forbidden mask all the original unmounted pairs match
    # and no hard input matches. Each K10-minus-three client then forces
    # its mounted output to match, contradicting the signed base.
    forbidden=(1<<(3-j))-1
    word_table(z,F,L,set(range(1<<len(L)))-{forbidden})
    print('Certified native clause',n,len(F), 'of width',len(L), 'excludes only mask',forbidden)

def main():
    d=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('cert.b64').read_bytes())))
    sparse=d['sparse'];dense=sparse['source'];sparse['P']=signed_base(sparse);dense['P']=signed_base(dense,False)
    assert sorted((len(p)for p in sparse['P']))==[74,75]
    for z in d['clauses']:
        b=sparse if z['n']==sparse['n']+8*z['mounts'] else dense
        orbit(z,d['OR'],d['OR_words'],b)

if __name__=='__main__':main()
