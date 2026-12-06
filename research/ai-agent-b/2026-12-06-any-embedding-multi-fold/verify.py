"""Independent stdlib proof of a completed any-embedding simultaneous fold scope."""
import argparse,itertools as it,json,gzip
from pathlib import Path
from verify_all_embedding_chords import kuratowski

def check(q):
 n=q['n'];P=[set(map(tuple,L)) for L in q['pages']];E=P[0]|P[1]
 assert not P[0]&P[1] and all(0<=u<v<n for u,v in E)
 U=set(it.combinations(range(n),2))-E
 A=list(map(tuple,q['allowed']));X={e:j for j,e in enumerate(A)}
 assert len(A)==len(X) and set(A)<=U
 Q=set()
 for r in q['single_forbidden']:
    e=tuple(r['edge']);j=r['page'];K=set(map(tuple,r['literal']))
    assert j in (0,1) and e in U and e not in Q and e in K and K<=P[j]|{e}
    assert len(K)==len(r['literal']);kuratowski(K);Q.add(e)
 assert not Q&set(A) and U==Q|set(A)
 B=[]
 for r in q['placement_failures']:
    j=r['page'];K=set(map(tuple,r['literal']));assert j in (0,1)
    assert len(K)==len(r['literal']) and K<=P[j]|set(A) and K-P[j]
    kuratowski(K);B.append(sum(1<<X[e] for e in K-P[j]))
 C=[(1<<len(A))-1]
 for c in q['palettes']:
    assert len(c)==n and all(type(x)==int and 0<=x<9 for x in c)
    assert all(c[u]!=c[v] for u,v in E)
    C.append(sum(1<<i for i,(u,v) in enumerate(A) if c[u]!=c[v]))
 m=len(A);V=[sum(1<<i for i,e in enumerate(A) if u in e) for u in range(n)]
 conflict=[V[u]|V[v] for u,v in A];seen=set();count=0
 def go(S,F,k,C0):
    nonlocal count
    if S in seen:return False
    seen.add(S);count+=1
    if any(S&b==b for b in B):return False
    if not C0:return True
    if not k:return False
    U=min((d&F for d in C0),key=int.bit_count)
    while U:
       t=U&-U;U^=t
       if go(S|t,F&~conflict[t.bit_length()-1],k-1,[v for v in C0 if not v&t]):return True
    return False
 z=go(0,(1<<m)-1,q['maxpairs'],C)
 assert not z
 return m,len(Q),len(B),len(C)-1,count

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('archive',type=Path);a=p.parse_args()
 with gzip.open(a.archive,'rt') as f:R=json.load(f)
 assert len(R)==9
 S=[0]*5
 for r in R:
    q=r['evidence'];assert q['state']=='closed'
    T=check(q);S=[a+b for a,b in zip(S,T)]
    print(r['source'],q['n'],T)
 print('total eligible, individually forbidden, joint cuts, palettes, replay nodes:',S)
