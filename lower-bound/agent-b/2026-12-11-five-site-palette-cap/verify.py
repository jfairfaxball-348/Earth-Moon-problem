"""Exact five-site palette clause, with a portable rotation and matching check."""
from pathlib import Path
import itertools as I,json
from rotation_replay import edge as E, verify_pages
D=Path(__file__).resolve().parent
def proper(n,F,w):
    return len(w)==n and all(0<=i<9 for i in w) and all(w[u]!=w[v]for u,v in F)
def assign(L):
    if not L:return True
    S,*R=sorted(L,key=len)
    return any(assign([T-{c}for T in R])for c in S)
def run():
    d=json.loads((D/'five.json').read_text());F=verify_pages(d)
    assert d['n']==15 and list(map(len,d['pages']))==[20,34]
    V=range(10);K=set(I.combinations(range(5),2));Q={e for e in F if max(e)<10}
    assert Q==K|{(1,5),(4,5),(3,6),(4,6),(3,7),(7,8),(4,8),(3,9),(4,9)}
    N=[{v for v in V if E(u,v) in F}for u in range(10,15)]
    assert N==[{0,1,3,4,5},set(range(5)),set(range(5)),{0,2,3,4,6},{3,4,7,8,9}]
    assert set(I.combinations(range(10,15),2))<=F
    valid,excluded=0,0
    for p,q,r,s,t in I.product(range(9),repeat=5):
        w=[0,1,2,3,4,p,q,r,s,t]
        if not proper(10,Q,w):continue
        L=[set(range(9))-{w[v]for v in A}for A in N]
        assert min(map(len,L))>=4
        bad=p==2 and q==1 and {r,s,t}=={0,1,2}
        assert assign(L)==(not bad)
        H=set(range(5));J=(0,3,4)
        for mask in range(8):
            R={j for i,j in enumerate(J) if mask>>i&1}
            filtered=[S&H if j in R else S-H for j,S in enumerate(L)]
            assert assign(filtered)==(bool(R) and assign([L[j]&H for j in R]))
        valid+=1;excluded+=bad
    assert valid==19551 and excluded==6
    assert proper(15,F,d['word9'])
    print('15/54: exact blocked words and every possible positive export subset replay.')
def feedback():
    z=json.loads((D/'five.json').read_text());D0=verify_pages(z)
    d=json.loads((D/'feedback.json').read_text());F=verify_pages(d)
    assert F==D0|{E(a,b)for a,b in I.product((10,13),(7,8,9))}|{(7,9),(8,9)}
    assert list(map(len,d['pages']))==[28,34] and proper(15,F,d['word9'])
    O={e for e in F if max(e)<10}
    N=[{v for v in range(10) if E(u,v) in F}for u in range(10,15)]
    ext=forced=0
    for p,q,r,s,t in I.product(range(9),repeat=5):
        w=[0,1,2,3,4,p,q,r,s,t]
        if not proper(10,O,w):continue
        L=[set(range(9))-{w[v]for v in A}for A in N]
        if {r,s,t}=={0,1,2}:assert not assign(L)
        if assign(L):
            ext+=1
            if {1,2}<={r,s,t} and 0 not in {r,s,t}:
                L[-1]-={0};assert not assign(L);forced+=1
    assert ext>0 and forced>0
    print('15/62: feedback forces a missing rim hue;',forced,'old states force literal export of the first rim hue.')
def base_load():
    z=json.loads((D/'underlay.json').read_text())
    return z,verify_pages(z),z['sulanke_original']
def check_word_cover(d,F):
    n=d['n'];W=d['all_pair_words']
    assert not d['forced_pairs'] and all(proper(n,F,w)for w in W)
    assert all(any(w[i]!=w[j]for w in W)for i,j in I.combinations(range(n),2))
    return len(W)
def audit_mounts():
    z,B,S=base_load()
    d=json.loads((D/'strong.json').read_text());F=verify_pages(d)
    assert (d['n'],len(F),list(map(len,d['pages'])))==(85,495,[249,246])
    assert F==B|set(map(tuple,d['added'])) and len(F-B)==25
    assert proper(85,F,d['word9']) and check_word_cover(d,F)==31
    a=json.loads((D/'mixed.json').read_text());G=verify_pages(a);n=a['old_n']
    assert (a['n'],n,len(G),list(map(len,a['pages'])))==(90,85,501,[252,249])
    Z={e for e in G if max(e)<85}
    assert Z==B-set(map(tuple,a['removed'])) and len(B-Z)==4
    assert all(nbr>=9 for nbr in (sum(u in e for e in G)for u in range(90)))
    c,t=S;q={i:j for j,i in enumerate(z['original_labels'])}
    K={E(q[u],q[v])for u,v in I.combinations(c,2)}|{E(q[u],q[v])for u,v in I.product(c,t)}|{E(q[u],q[v])for u,v in zip(t,t[1:]+t[:1])}
    assert K<=Z&F
    N=range(85,90)
    assert set(I.combinations(N,2))<=G
    C={E(u,v)for u,v in G if u in N or v in N}
    assert len(C)==35 and all(sum(E(u,v)in G for v in range(n))==5 for u in N)
    assert all(u<49 for u,v in C if u<85)
    assert all(E(i,j)not in B-Z for i,j in B if max(i,j)>=49)
    old=a['word_closed'];assert proper(85,Z,old)
    L=[set(range(9))-{old[v]for v in range(n)if E(u,v)in G}for u in N]
    assert all(len(S)==4 and S==L[0]for S in L) and not assign(L)
    assert proper(90,G,a['word9'])
    T=json.loads((D/'irredundant.json').read_text())
    blocks=[list(range(i,i+6))for i in range(49,85,6)]+[list(range(85,90))]
    assert len(T)==len(blocks)==7
    for i,(j,U,C,word) in enumerate(T):
        assert i==j and U==blocks[i]
        H={e for e in G if not set(e)&set(U)}
        assert proper(90,H,word)
        assert list(C)==[sorted(v for v in range(49)if E(u,v)in G)for u in U]
        W=[{word[v]for v in Q}for Q in C]
        assert all(V==W[0]and len(V)==(4 if i<6 else 5)for V in W)
        assert not assign([set(range(9))-V for V in W])
    k=check_word_cover(a,G)
    print('85/495: 25 literal contacts, exact nine; 31 words separate all pairs.')
    print('90/501: seven individually necessary clauses; exact nine; all pairs separated by',k,'words.')

if __name__=='__main__':run();feedback();audit_mounts()
