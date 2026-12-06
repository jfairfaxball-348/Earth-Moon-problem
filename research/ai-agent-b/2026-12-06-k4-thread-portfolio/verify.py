"""Exact abstract palette checks and literal triangle-free certificates."""
import argparse,collections,gzip,itertools as I,json
from pathlib import Path
A=list(I.combinations(range(4),2))
def thread(P,k):
    L=U=P[-1];b=P[-1]
    for x,y in reversed(tuple(zip(P,P[1:]))):
        if x+y>k:return ()
        L,U=max(0,x+b-k,x+y+b-k-U),min(x,b,b-L)
        if L>U:return ()
    return L,U

def palettes(n,w,I0):
    a,b,c,d=w;F=(1<<a)-1
    def valid(x,y,k):
        t=(x&y).bit_count();l,h=I0[k]
        return l<=t<=h
    def sets(v):return [sum(P) for P in I.combinations((1<<j for j in range(n)),v)]
    C=[w for w in sets(c) if valid(F,w,1)]
    D=[w for w in sets(d) if valid(F,w,2)]
    for x in range(I0[0][0],I0[0][1]+1):
       B=((1<<x)-1)|(((1<<(b-x))-1)<<a)
       for y in C:
          if not valid(B,y,3):continue
          if any(valid(B,z,4) and valid(y,z,5) for z in D):return True
    return False

def check(q):
    n=q['n'];E={tuple(e) for e in q['edges']};c=q['proper10']
    assert len(c)==n and all(type(a)==int and 0<=a<10 for a in c) and all(c[u]!=c[v] for u,v in E)
    V=q['weights'];tr=q['threads'];paths=[(V[a],*W,V[b]) for (a,b),W in zip(A,tr)]
    K=tuple(thread(W,9) for W in paths)
    assert all(K) and list(map(list,K))==q['terminal_intervals'] and not palettes(9,V,K)
    w=list(V);Q=[]
    for (a,b),P in zip(A,tr):
        B=[a]
        for h in P:B.append(len(w));w.append(h)
        B.append(b);Q.extend(zip(B,B[1:]))
    assert w==q['banks'] and list(map(list,Q))==q['quotient'] and sum(w)==n
    D=[range(u,u+s) for u,s in zip(I.accumulate([0]+w[:-1]),w)]
    W={tuple(sorted(e)) for u,v in Q for e in I.product(D[u],D[v])}
    W.update(e for L in D for e in I.combinations(L,2))
    assert E==W
    if q['geometry']=='triangle-free-density':
       r=q['obstruction'];U={tuple(e) for e in r['edges']};V=sorted({v for e in U for v in e})
       assert U<=E and V==r['vertices'] and len(U)>4*len(V)-8
       assert not any(all(e in U for e in I.combinations(T,2)) for T in I.combinations(V,3))
    else:assert q['geometry']=='budget' and q['obstruction'] is None
    return E

def main():
 p=argparse.ArgumentParser();p.add_argument('evidence',type=Path);a=p.parse_args()
 with gzip.open(a.evidence,'rt') as f:q=json.load(f)
 Z=[check(T) for T in q['roots']];counts=collections.Counter(x['geometry'] for x in q['roots'])
 for r in q['aliases']:
    c=r['proper10'];P=r['map'];n=r['n'];E={tuple(e) for e in r['edges']}
    assert len(c)==n and all(type(a)==int and 0<=a<10 for a in c) and all(c[u]!=c[v] for u,v in E)
    assert sorted(P)==list(range(n)) and {tuple(sorted((P[u],P[v]))) for u,v in E}==Z[r['alias']]
 print(len(Z),'exact-ten abstract graphs',len(q['aliases']),'literal aliases',counts)
if __name__=='__main__':main()
