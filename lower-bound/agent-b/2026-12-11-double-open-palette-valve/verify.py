"""Independent geometry and exact old-input response for the two-sided palette valve."""
import itertools as I,json
from pathlib import Path
from rotation_replay import edge as E,verify_pages
D=Path(__file__).resolve().parent
def proper(w,F,n):
    return len(w)==n and min(w)>=0 and max(w)<9 and all(w[a]!=w[b]for a,b in F)
def hc(V):
    return {E(u,v)for u,v in I.combinations(V,2)}
def match(ls):
    bins={0}
    for L in sorted(ls,key=len):
        nxt={b|(1<<v)for b in bins for v in L if not (b>>v&1)}
        if not nxt:return False
        bins=nxt
    return True
def core(z):
    F=verify_pages(z);assert proper(z['word9'],F,12);P=[set(map(tuple,p))for p in z['pages']]
    root,b,c,d,h=z['terminals'];assert [root,b,c,d,h]==[8,9,10,11,1]
    assert F==hc(range(8))|{(8,9),(10,11),(8,11)}|{E(u,v)for u,v in I.product(range(4),(8,9)) if [u,v]!=[1,8]}|{E(u,v)for u,v in I.product(range(4,8),(10,11))}
    for i,q in enumerate(z['two_open']):
        R=[set(map(tuple,p))for p in q['pages']];assert R[i]==P[i]|{E(root,h)} and R[1-i]==P[1-i]
        assert verify_pages(q)==F|{E(root,h)}
    C=[[v for v in range(8,12)if E(u,v)in F]for u in range(8)]
    seen=[0,0]
    for x,y in I.permutations(range(9),2):
        if y==0:continue
        w={8:0,9:1,10:x,11:y}
        L=[set(range(9))-{w[v]for v in N}for N in C];opts=set()
        for k in range(9):
            if k not in L[1]:continue
            V=L.copy();V[1]={k}
            if match(V):opts.add(k)
        eq={x,y}=={0,1}
        assert opts==({0}if eq else set(range(9))-{1})
        seen[eq]+=1
    assert seen==[63,1]
    print('12/46 valve: both openings actual, exact output set for 64 normalized inputs.')
    return F

def arrays(raw,template):
    for z in raw:
        F=verify_pages(z);m=len(z['marks']);assert proper(z['word9'],F,z['n'])
        assert m in (3,5,6) and z['n']==1+11*m
        old=z['marks'];Z=set();W=[]
        T=[set(map(tuple,p))for p in z['pages']]
        Q=[set(map(tuple,p))for p in z['controller']]
        assert Q[0]|Q[1]==hc(range(m)) and not Q[0]&Q[1]
        for j,row in enumerate(old):
            f={v:0 if v==8 else 1+11*j+v-int(v>8)for v in range(12)}
            assert row==[f[v]for v in (8,9,10,11,1)]
            W.append(f[1])
            G={E(f[u],f[v])for u,v in template}
            assert G<=F and not G&Z
            Z|=G
        assert F==Z|hc(W)
        for i in (0,1):assert {E(W[u],W[v])for u,v in Q[i]}<=T[i]
        print(m,'palette-equality inputs at one true shared root:',z['n'],len(F),list(map(len,z['pages'])))
def shared_edge(template):
    z=json.loads((D/'shared_edge.json').read_text());G=verify_pages(z)
    assert (z['n'],len(G),list(map(len,z['pages'])))==(42,187,[94,93]) and proper(z['word9'],G,42)
    H={(0,1)};out=[]
    for i,k in enumerate(z['marks']):
        f={v:(0 if v==8 else 1 if v==9 else 2+10*i+v-2*int(v>9))for v in range(12)}
        assert k==[f[v]for v in (8,9,10,11,1)]
        out.append(f[1])
        F={E(f[u],f[v])for u,v in template}
        assert F&H=={(0,1)};H|=F
    assert G==H|hc(out);print('42/187: four palette states at one actual common input edge.')

def fused_groups(template):
    z=json.loads((D/'fused_groups.json').read_text());G=verify_pages(z)
    assert (z['n'],len(G))==(43,185)and proper(z['word9'],G,43)
    H=set();n=3
    for i,k in enumerate(z['marks']):
        f={8:0,1:1+i//2}
        for u in range(12):
            if u not in f:f[u]=n;n+=1
        assert k==[f[u]for u in (8,9,10,11,1)]
        F={E(f[u],f[v])for u,v in template}
        assert not H&F;H|=F
    assert G==H|{(1,2)}
    print('43/185: two OR groups joined by one native comparison.')

def exact_ten_target(template):
    z=json.loads((D/'exact_target.json').read_text())
    d=z['sources'];F=verify_pages(d);S=[0,1,2,3,11,12,13,14]
    assert hc(S)<=F and d['n']==15
    D0={i:{v if u==i else u for u,v in F if i in (u,v)}for i in range(15)}
    P=(4,10);Q=[[2,v]for v in (5,6,7,8,9,12,13,14)]
    assert P in F and all(tuple(q) in F for q in Q)
    assert Q==z['comparison_pairs']
    def one(A):
        if len(A)==15:
            assert any({A[u]for u in q}=={A[u]for u in P}for q in Q);return 1
        L=[(set(range(9))-{A[t]for t in D0[i]if t in A},i)for i in range(15)if i not in A]
        C,i=min(L,key=lambda x:(len(x[0]),x[1]))
        return sum(one({**A,i:j})for j in C)
    assert one(dict(zip(S,range(8))))==48
    maps=[{int(u):v for u,v in M.items()}for M in z['old_maps']]
    assert len(maps)==2 and set(maps[0].values())&set(maps[1].values())=={0}
    assert all(M[P[0]]==0 for M in maps)
    A={(1,2)}
    for m in maps:A|={E(m[a],m[b])for a,b in F}
    U=set.union(*[set(m.values())for m in maps])|{1,2}
    assert len(z['receiver_maps'])==16
    for i,(j,L) in enumerate(z['receiver_maps']):
        assert j==i//8;L={int(u):v for u,v in L.items()}
        r,s=Q[i%8];m=maps[j]
        assert [L[u]for u in (8,9,10,11,1)]==[0,m[P[1]],m[r],m[s],1+j]
        V={L[u]for u in range(8)if u!=1}
        assert len(V)==7 and not V&U;U|=V
        A|={E(L[u],L[v])for u,v in template-{(8,11)}}
    assert len(A)==831 and A==set(map(tuple,z['edges'])) and len(U)==z['n']==143
    # Every nine-word of the whole graph would restrict to both crowns.
    # Each has an active valve, forcing its output to be the shared root hue,
    # in direct conflict with (1,2). The ten-word gives the other direction.
    assert len(z['coloring'])==143 and all(0<=c<10 for c in z['coloring'])
    assert all(z['coloring'][a]!=z['coloring'][b]for a,b in A)
    print('143/831 A/B target: exact ten proved; no two-page split supplied.')

if __name__=='__main__':
    z,*arrays0=json.loads((D/'graph.json').read_text());F=core(z);arrays(arrays0,F);shared_edge(F);fused_groups(F);exact_ten_target(F)
