"""Verify literal layers and exact nine-colour product tables for positive quota veto arrays."""
from pathlib import Path
from itertools import combinations
import json
from rotation import rotation,e

D=json.loads(Path(__file__).with_name('certificate.json').read_bytes())
C=D['cell']; authority={0,1,2,3,4,5,7}
def layers(d):
    assert len(d['pages'])==len(d['rot'])==2
    P=[]
    for rows,R in zip(d['pages'],d['rot'],strict=True):
        E={tuple(f)for f in rows}
        assert len(E)==len(rows) and len(R)==d['n']
        rotation(R,E);P.append(E)
    assert not P[0]&P[1]
    return P
def word(w,n,E):
    assert len(w)==n and all(0<=c<9 for c in w)
    assert all(w[a]!=w[b]for a,b in E)
def mode(w,pairs):
    return sum((w[a]==w[b])<<i for i,(a,b) in enumerate(pairs))

P=layers(C);E=P[0]|P[1]
assert C['n']==14 and len(E)==53 and C['ports']==[[10,11],[8,9],[8,13]]
assert any(8 in f for f in P[0]) and not any(8 in f for f in P[1])
assert {f for f in E if 13 in f}=={(12,13)} and (12,13) in P[1]
assert (8,10) in E
assert set(combinations(sorted(authority),2))<=E
assert all(e(a,u) in E for a in authority for u in (6,12))
for u,v,well in ((10,11,12),(8,9,6)):
    assert all(e(a,u) in E or e(a,v) in E for a in authority|{well})
# If the two input comparisons agree, their selected adjacent ends use the two
# nonauthority hues. Well 12 must take the hue of 8. Its actual edge to 13 vetoes the output.
CW={int(m):w for m,w in C['word'].items()}
assert set(CW)==set(range(7))
for m,w in CW.items():
    word(w,14,E)
    assert mode(w,C['ports'])==m
    if m&3==3:assert w[8]==w[12]

def quota(A):
    P0=layers(A);H=P0[0]|P0[1]
    F=A['flags'];S=set(A['pool']);tips=[b for a,b in F]
    assert tips==list(range(8,A['n']))
    assert set(combinations(range(8),2))<=H
    assert all(a not in S for a,b in F)
    for a,b in F:
        assert S|{a}=={c for c in range(8)if e(c,b) not in H}
    J={f for f in H if min(f)>=8}
    for a,b in J:
        assert F[a-8][0]!=F[b-8][0]
    def possible(R,U):
        if not R:return True
        a,*X=R
        for c in range(len(S)+1):
            if any(c==j and e(a,b)in J for b,j in U):continue
            if possible(X,U+[(a,c)]):return True
        return False
    Q={m for m in range(1<<len(F)) if possible([b for i,b in enumerate(tips)if not (m>>i&1)],[])}
    W={int(m):w for m,w in A['words'].items()}
    assert set(W)==Q
    for m,w in W.items():
        word(w,A['n'],H)
        assert mode(w,F)==m
    return P0,W

for R,expect in zip(D['assemblies'],[(60,270),(73,328),(86,387)],strict=True):
    A,Z=R['quota'],R['array'];AP,AW=quota(A);F=A['flags']
    Q=layers(Z);T=[set(Q0)for Q0 in AP];seen=set(range(A['n']))
    assert (Z['n'],sum(map(len,Q)))==expect
    assert Z['shared_input_root'] is None
    maps=[{int(a):b for a,b in d.items()}for d in Z['maps']]
    for (s,t),M,flip in zip(F,maps,Z['flips'],strict=True):
        assert set(M)==set(range(14)) and len(set(M.values()))==14
        assert (M[8],M[13])==(s,t)
        assert set(M.values())&seen=={s,t}
        seen|=set(M.values())
        for h in (0,1):
            U={e(M[u],M[v])for u,v in P[h^flip]}
            assert not U&(T[0]|T[1])
            T[h]|=U
    assert seen==set(range(Z['n'])) and T==Q
    # The exact profile is a direct product conditioned on each marked bit:
    # shared pair only -> forget names and extend via a local permutation.
    total=0
    for m,w0 in AW.items():
        w=list(w0)+[-1]*(Z['n']-A['n'])
        k=1
        for i,(M,(s,t)) in enumerate(zip(maps,F,strict=True)):
            z=m>>i&1;choices=[v for v in CW if v>>2&1==z];k*=len(choices)
            for v in choices:
                c=CW[v];perm={c[8]:w[s],c[13]:w[t]}
                assert len(perm)==len(set(perm.values()))
                perm.update(zip(sorted(set(range(9))-perm.keys()),sorted(set(range(9))-set(perm.values())),strict=True))
                assert [perm[c[8]],perm[c[13]]]==[w[s],w[t]]
                assert all(perm[c[a]]!=perm[c[b]]for a,b in E)
                # Fill with a checked local word; all legal choices extend independently.
                for a,b in M.items():w[b]=perm[c[a]]
        word(w,Z['n'],Q[0]|Q[1]);assert mode(w,F)==m
        total+=k
    assert total==Z['mode_count']
    print(Z['n'],list(map(len,Q)),len(AW),total,'exact states')
print('Opposite-isolate output, no placement assumption on host flag pairs, ordinary nine-colour controls.')
if 'shared_roots' in D:
    def pattern(w,at):
        d={}
        return tuple(d.setdefault(w[i],len(d))for i in at)
    B={}
    for m,p,w in D['boundary_words']:
        word(w,14,E)
        p=tuple(p)
        assert mode(w,C['ports'])==m and pattern(w,(8,10,13))==p
        B[m,p]=w
    expect={(m,p)for m in range(7)for p in ([(0,1,0)]if m&4 else [(0,1,1),(0,1,2)])}
    assert set(B)==expect
    for Z in D['shared_roots']:
        A=Z['host'];AP,AW=quota(A);F=A['flags'];q=Z['root']
        assert q==A['n']
        Q=layers(Z)
        Star=[set(map(tuple,p))for p in Z['star']]
        for p,r in zip(Star,Z['star_rot'],strict=True):
            assert len(r)==q+1
            rotation(r,p)
        assert not Star[0]&Star[1]
        T=[{f for f in p if q not in f}for p in Star]
        assert T[0]|T[1]==AP[0]|AP[1]
        X=set(Z['shared_indices']);assert X
        assert set(Star[0]|Star[1])-(T[0]|T[1])=={e(q,u)for i in X for u in F[i]}
        seen=set(range(q+1))
        for i,((a,b),(md,h)) in enumerate(zip(F,Z['maps'],strict=True)):
            M={int(u):v for u,v in md.items()}
            assert set(M)==set(range(14)) and len(set(M.values()))==14
            assert (M[8],M[13])==(a,b)
            assert set(M.values())&seen==({a,b,q} if i in X else {a,b})
            if i in X:
                assert M[10]==q and e(a,q)in Star[h] and e(b,q)in Star[h^1]
            seen|=set(M.values())
            for s in (0,1):
                T[s]|={e(M[u],M[v])for u,v in P[s^h]}
        assert T==Q and seen==set(range(Z['n']))
        assert (Z['n'],sum(map(len,Q)))==(A['n']+1+12*len(F)-len(X),len(AP[0]|AP[1])+53*len(F)-len(X)+len({F[i][0]for i in X}))
        # q may take any hue different from the shared output roots. All
        # possible boundary partitions then have checked extensions for all
        # masks allowed by the same formula, so the rooted sum adds no hidden
        # Boolean restriction. Generate one whole word per host quota state.
        total=0
        for m,w0 in AW.items():
            w=list(w0)+[-1]*(Z['n']-A['n'])
            w[q]=next(h for h in range(9) if all(w[F[i][0]]!=h for i in X))
            count=1
            for i,((a,b),(md,h)) in enumerate(zip(F,Z['maps'],strict=True)):
                M={int(u):v for u,v in md.items()}
                choices=[v for v in CW if v>>2&1==(m>>i&1)]
                count*=len(choices)
                if i in X:
                    p=pattern(w,(a,q,b))
                    z=B[choices[-1],p];at=[(8,a),(10,q),(13,b)]
                else:
                    z=CW[choices[-1]];at=[(8,a),(13,b)]
                perm={z[u]:w[v]for u,v in at}
                assert len(perm)==len(set(perm.values()))
                perm.update(zip(sorted(set(range(9))-perm.keys()),sorted(set(range(9))-set(perm.values())),strict=True))
                for u,v in M.items():
                    assert w[v] in (-1,perm[z[u]])
                    w[v]=perm[z[u]]
            word(w,Z['n'],Q[0]|Q[1]);assert mode(w,F)==m
            total+=count
        print('actual common-root array:',Z['n'],list(map(len,Q)),sorted(X),total,'exact states')
