"""Native rotations and exact extension/readout of tied-free palette detectors."""
import itertools as I,json
from pathlib import Path
from rotation_replay import edge as E,verify_pages
D=Path(__file__).resolve().parent

def match(ls):
    bins={0}
    for q in sorted(ls,key=int.bit_count):
        nxt=set()
        for b in bins:
            t=q&~b
            while t:
                i=t&-t;t-=i;nxt.add(b|i)
        if not nxt:return False
        bins=nxt
    return True

def bits(vs):
    return sum(1<<v for v in set(vs))

def main():
 for z in json.loads((D/'detectors.json').read_text()):
    F=verify_pages(z);k,s=z['k'],z['s'];t=10-k;n=k+2*t
    assert n==z['n'];V=range(k);P=range(k,k+t);Q=range(k+t,n)
    a,b=range(s),range(s,k)
    E0={e for S in (V,P,Q)for e in I.combinations(S,2)}|{E(u,v)for U,S in ((a,P),(b,Q))for u,v in I.product(U,S)}
    M=[];modes=''
    if z['name'].startswith('clip'):
        *_,clip,modes=z['name'].split('-');clip=int(clip)
        if modes in ('L','B'):
            M.extend(I.product(range(1,s),range(k+t,k+t+clip)))
        if modes in ('R','B'):
            M.extend(I.product(range(s+1,k),range(k,k+clip)))
    assert F==E0|{E(u,v)for u,v in M}
    W=z['word9'];assert len(W)==n and max(W)<9 and all(W[u]!=W[v]for u,v in F)
    C0=[sorted(z for z in list(P)+list(Q)if E(u,z)in F)for u in V]
    p=set(range(t));seen=[0,0]
    for x in I.permutations(range(9),t) if M else I.combinations(range(9),t):
        w=dict(zip([*P,*Q],[*range(t),*x]));q=set(x)
        L=[511^bits(w[v]for v in S)for S in C0]
        ans=match(L);assert ans==(p!=q)
        if not ans:continue
        A=q-p;B=p-q
        if len(A)==1:
            x1,=A;y1,=B
            if modes in ('L','B') and all(not (L[u]>>x1&1)for u in a if u!=0):
                H=L.copy();H[0]&=~(1<<x1);assert not match(H);seen[0]+=1
            if modes in ('R','B') and all(not (L[u]>>y1&1)for u in b if u!=s):
                H=L.copy();H[s]&=~(1<<y1);assert not match(H);seen[1]+=1
    assert (modes not in ('L','B')or seen[0]>0)and(modes not in ('R','B')or seen[1]>0)
    print(z['name'],n,len(F),list(map(len,z['pages'])),'verified; named output branches',seen)
if __name__=='__main__':main()
