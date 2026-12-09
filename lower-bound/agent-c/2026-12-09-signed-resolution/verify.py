"""Solver-free replay: mixed-triad contractions, signed resolution and common switch."""
import itertools as I, json, base64, lzma, hashlib
from pathlib import Path

def e(a,b):
    assert a!=b
    return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def ES(x):return {e(*p) for p in x}
def rot(n,F,R):
    assert len(R)==n
    D={(a,b) for a,L in enumerate(R) for b in L}
    assert len(D)==sum(map(len,R)) and {e(*d) for d in D}==F
    assert all(0<=a<n and 0<=b<n and (b,a) in D for a,b in D)
    unseen=set(range(n))
    while unseen:
        V=[unseen.pop()]
        for v in V:
            for u in R[v]:
                if u in unseen:
                    unseen.remove(u);V.append(u)
        B={(a,b) for a in V for b in R[a]};m=len(B)//2;f=int(not B)
        while B:
            a,b=start=min(B)
            while True:
                B.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
                if (a,b)==start:break
            f+=1
        assert len(V)-m+f==2

def pages(row):
    P=[ES(p) for p in row['pages']];assert len(P)==2 and not P[0]&P[1]
    assert all(len(p)==len(q) for p,q in zip(P,row['pages']))
    for p,R in zip(P,row['rotations']):rot(row['n'],p,R)
    if 'aperture_rotations' in row:
        t=tuple(row['ports'][0]);assert t not in P[0]|P[1]
        for p,R in zip(P,row['aperture_rotations']):rot(row['n'],p|{t},R)
    return P

def mask(w,A):return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(A))
def word(row,w,k):
    assert len(w)==row['n'] and all(isinstance(c,int) and 0<=c<9 for c in w)
    assert all(w[u]!=w[v] for p in row['pages'] for u,v in p)
    assert mask(w,row['ports'])==k

def fold(H,G,expected):
    P=pages(G);M=G['fold'];assert set(M)==set(range(G['n']))
    assert len(M)==H['n']
    assert P[0]|P[1]=={e(M[u],M[v]) for p in H['pages'] for u,v in p}
    W={}
    for w in H['table'].values():
        z=[-1]*G['n'];ok=True
        for v,u in enumerate(M):
            if z[u]!=-1 and z[u]!=w[v]:ok=False;break
            z[u]=w[v]
        if ok:
            k=mask(z,G['ports']);word(G,z,k);W[k]=z
    assert set(W)==expected
    return W

def merge(w,z,M,n):
    old=len(w);d={}
    for a,b in M.items():
        if b<old:
            if z[a] in d:assert d[z[a]]==w[b]
            d[z[a]]=w[b]
    assert len(set(d.values()))==len(d)
    free=iter(c for c in range(9) if c not in d.values())
    for c in range(9):
        if c not in d:d[c]=next(free)
    ans=w+[-1]*(n-old)
    for a,b in M.items():ans[b]=d[z[a]]
    assert ans[:old]==w
    return ans

def smodule(T,v):
    P=[ES(T['pages'][0]),{e(10 if x==v else x,10 if y==v else y) for x,y in T['pages'][1]}]
    return dict(n=11,pages=[sorted(p) for p in P],ports=T['ports']+[[v,10]])

def attachment(host,row,T,L,W):
    P=pages(row);n=host['n'];M={int(k):v for k,v in row['map'].items()};assert set(M)==set(range(11)) and len(set(M.values()))==11
    x,s=row['shared'];v=row['split'];S=smodule(T,v);p,q=host['ports'][x],host['ports'][s]
    assert set(M.values())&set(range(n))==set(p+q)
    assert e(M[0],M[1])==tuple(p) and e(M[v],M[10])==tuple(q)
    assert row['ports']==host['ports']+[list(e(M[a],M[b])) for a,b in S['ports'][1:3]]
    for i in range(2):assert P[i]==ES(host['pages'][i])|{e(M[a],M[b]) for a,b in S['pages'][i^row['flips'][2]]}
    assert all(e(a,b) in ES(host['pages'][0])|ES(host['pages'][1]) for a,b in I.product(p,q))
    ans={}
    for k,w in W.items():
        for b in range(4):
            j=(k>>x&1)|(b<<1)|((k>>s&1)<<3)
            if j not in L[str(v)]:continue
            z=merge(w,L[str(v)][j],M,row['n']);m=k|(b<<len(host['ports']));word(row,z,m);ans[m]=z
    return ans

def verify(D):
    H=D['source'];P=pages(H);U=P[0]|P[1]
    assert H['n']==16 and len(U)==79
    assert H['ports']==[[0,1],[0,2],[1,2],[3,4],[5,6]]
    assert K(range(10))-U==ES(H['ports'])
    C=H['cls'];assert len(C)==10 and len(set().union(*map(set,C)))==sum(map(len,C))
    assert C[:3]==[[0,1,2],[3,4],[5,6]] and all(len(c)==1 for c in C[3:])
    assert all(any(e(x,y) in U for x,y in I.product(a,b)) for a,b in I.combinations(C,2))
    W={int(k):w for k,w in H['table'].items()}
    assert set(W)=={i|j for i in (0,1,2,4,7) for j in (0,8,16,24) if (i or j) and (i!=7 or j!=24)}
    for k,w in W.items():word(H,w,k)
    # All-distinct triad plus both ordinary pairs different yields a literal rainbow K10.
    # All-agree triad and both pairs agreeing yields 10 pairwise adjacent hue classes.
    # Other 18 masks extend by the source's literal words.
    B=D['nand2'];G=D['nand3'];
    assert B['fold'][:3]==[0,0,0] and len(set(B['fold'][3:]))==13 and 0 not in B['fold'][3:]
    a,b=G['folded'];assert G['fold'][a]==G['fold'][b] and len(set(G['fold']))==15
    assert B['ports']==[list(e(B['fold'][x],B['fold'][y])) for x,y in H['ports'][3:]]
    assert G['ports']==[list(e(G['fold'][a],G['fold'][3-a-b]))]+[list(e(G['fold'][x],G['fold'][y])) for x,y in H['ports'][3:]]
    assert (B['n'],len(ES(B['pages'][0])|ES(B['pages'][1])))==(14,65)
    assert (G['n'],len(ES(G['pages'][0])|ES(G['pages'][1])))==(15,72)
    fold(H,B,set(range(3)));WG=fold(H,G,set(range(7)))
    print('NAND2 14/65: 3 modes; NAND3 15/72: 7 modes; first port cofacial')
    T=D['tile'];Q=pages(T);assert T['ports']==[[0,1],[2,3],[4,5]] and Q[0]|Q[1]==K(range(10))-ES(T['ports'])
    L={v:{int(k):w for k,w in W.items()} for v,W in D['split_words'].items()}
    for v,LW in L.items():
        v0=int(v);assert v0 in range(6,10);S=smodule(T,v0);assert set(LW)==set(range(16))-{8}
        for k,w in LW.items():
            word(S,w,k);assert all(w[x]!=w[y] for x,y in I.product(S['ports'][0],S['ports'][3]))
    # The omitted signed mask would recover a rainbow T on folding split copies.
    R=D['signed'];assert R['shared']==[0,1];WR=attachment(G,R,T,L,WG)
    assert R['n']==22 and list(map(len,R['pages']))==[55,57]
    assert set(WR)=={m for m in range(32) if m&7!=7 and not(m&2 and not m&1 and not m&24)}
    assert len(WR)==26 and {k>>1 for k in WR}==set(range(16))-{3}
    print('SIGNED 22/112: 26 full; 15 projected modes; internal port cofacial')
    J=D['double'];left,right=J['left'],J['right'];assert left['shared']==[0,3] and right['shared']==[2,4]
    WL=attachment(H,left,T,L,W);attachment(H,right,T,L,W)
    assert J['added']==[[0,1],[1,2]]
    M={int(k):(v+7 if v>=16 else v) for k,v in right['map'].items()};P=pages(J)
    for i in range(2):assert P[i]==ES(left['pages'][i])|{e(a+7 if a>=16 else a,b+7 if b>=16 else b) for a,b in right['pages'][i]}|({(0,1),(1,2)} if i==0 else set())
    assert J['ports']==H['ports']+left['ports'][-2:]+[[v+7 for v in p] for p in right['ports'][-2:]]
    WJ={}
    for k,w in WL.items():
        if k&5:continue
        for b in range(4):
            j=(k>>2&1)|(b<<1)|((k>>4&1)<<3)
            if j not in L[str(right['split'])]:continue
            z=merge(w,L[str(right['split'])][j],M,30);m=k|(b<<7);word(J,z,m);WJ[m]=z
    # triad rainbow iff z=0, given real aperture edges. Then u or v is true;
    # both signed constraints force some outer pair true. Every allowed projected mask extends.
    assert len(WJ)==82 and {((m>>1)&1)|((m>>5)<<1) for m in WJ}==set(range(1,32))
    assert list(map(len,J['pages']))==[81,80]
    print('DOUBLE 30/161: 82 full; all 31 nonzero five-way projected masks')
    S=D['switch'];P=pages(S);M={int(k):v for k,v in S['map'].items()};t=R['ports'][0]
    assert set(M)==set(range(22)) and len(set(M.values()))==22 and set(M.values())&set(range(22))==set(t)
    assert all(M[v]==v for v in t)
    assert S['ports']==R['ports']+[[M[u],M[v]] for u,v in R['ports'][1:]]
    for i in range(2):assert P[i]==ES(R['pages'][i])|{e(M[a],M[b]) for a,b in R['pages'][i]}
    WS={}
    for k,w in WR.items():
        for j,z in WR.items():
            if k&1!=j&1:continue
            m=k|((j>>1)<<5);ww=merge(w,z,M,42);word(S,ww,m);WS[m]=ww
    def need(x):return bool(x&1 and not x&12)
    def veto(x):return x&3==3
    allowed={a|(b<<4) for a,b in I.product(range(16),repeat=2) if not ((need(a) or need(b)) and (veto(a) or veto(b)))}
    assert len(WS)==340 and {m>>1 for m in WS}==allowed and len(allowed)==219
    assert list(map(len,S['pages']))==[110,114]
    print('SWITCH 42/224: 340 full; 219 projected; shared control cofacial')
    N=D['nae_partial'];P=pages(N);F=ES(N['edges']);assert len(F)==81 and len(P[0]|P[1])==79
    assert F==(P[0]|P[1])|{e(a,b) for a,b,p in N['assigned'] if p==2}
    assert K(N['kernel'])-F==ES(N['ports'])
    assert len(N['cls'])==10 and all(any(e(a,b) in F for a,b in I.product(x,y)) for x,y in I.combinations(N['cls'],2))
    print('NAE target 16/81: only 79 edges placed; unknown')
    print('PASS')
if __name__=='__main__':
    raw=base64.b64decode(Path(__file__).with_name('certificate.xz.b64').read_text())
    assert hashlib.sha256(raw).hexdigest()=='20364e4d004688f40bbc6474580bd444785968f27fd29cea0eec7e9a163ccf54'
    verify(json.loads(lzma.decompress(raw)))
