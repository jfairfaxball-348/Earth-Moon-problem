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
if __name__=='__main__':
    z,*arrays0=json.loads((D/'graph.json').read_text());arrays(arrays0,core(z))
