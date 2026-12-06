"""Independent pure Python replay for completed joint fold/chord scopes."""
import argparse,gzip,itertools as it,json
from pathlib import Path
from verify_all_embedding_chords import kuratowski

def verify(q):
 assert q['state']=='closed'
 n=q['n'];P=[set(map(tuple,z)) for z in q['pages']];E=P[0]|P[1]
 U=set(it.combinations(range(n),2))-E;A=[set(map(tuple,z)) for z in q['allowed']]
 assert not P[0]&P[1] and all(D<=U for D in A)
 rejected=[set(),set()]
 for r in q['single_forbidden']:
    j=r['page'];e=tuple(r['edge']);F=set(map(tuple,r['literal']))
    assert j in (0,1) and e in U and e not in rejected[j] and len(F)==len(r['literal']) and e in F and F<=P[j]|{e}
    assert e not in A[j];rejected[j].add(e);kuratowski(F)
 assert all(rejected[j]|A[j]==U for j in (0,1))
 M=sorted(A[0]&A[1]);X=sorted((j,e) for j in (0,1) for e in A[j]);B={e:i for i,e in enumerate(X)};ob=[];pal=[]
 for r in q['records']:
    if 'palette' in r:
       c=r['palette'];assert len(c)==n and all(type(d)==int and 0<=d<9 for d in c) and all(c[u]!=c[v] for u,v in E)
       pal.append(({e for e in M if c[e[0]]!=c[e[1]]},sum(1<<i for i,(_,(u,v)) in enumerate(X) if c[u]==c[v])))
    else:
       j=r['page'];K=set(map(tuple,r['K']));F=set(map(tuple,r['chosen_folds']));Z=set(map(tuple,r['chosen_chords']))
       assert j in (0,1) and F<=set(M) and Z<=A[j] and not F&Z and K-P[j]==F|Z
       assert len(K)==len(r['K']) and F|Z;kuratowski(K)
       ob.append((F,sum(1<<B[j,e] for e in Z)))
 nodes=0
 for d in range(1,min(q['pair_cap'],len(M))+1):
    for F in map(set,it.combinations(M,d)):
       if len({u for e in F for u in e})!=2*d:continue
       N={m for f,m in ob if f<=F}
       if 0 in N:continue
       C=tuple(sorted({p for s,p in pal if not s&F}))
       available=sum(1<<i for i,(j,e) in enumerate(X) if e not in F)
       seen=set();lim=[3*n-6-len(P[j])-d for j in (0,1)]
       if min(lim)<0:continue
       def rec(mask,U,r,C0,l0,l1):
           nonlocal nodes
           if mask in seen:return False
           seen.add(mask);nodes+=1
           if any(mask&m==m for m in N):return False
           if not C0:return True
           if r<=0:return False
           cur=min((v&U for v in C0),key=int.bit_count)
           while cur:
              x=cur&-cur;cur^=x;j,e=X[x.bit_length()-1]
              if (l0,l1)[j]<=0:continue
              b=1<<B[1-j,e] if (1-j,e) in B else 0
              if rec(mask|x,U&~(x|b),r-1,tuple(v for v in C0 if not v&x),l0-int(j==0),l1-int(j==1)):return True
           return False
       assert not rec(0,available,q['chord_cap'],C,*lim)
 return len(M),sum(map(len,rejected)),len(ob),len(pal),nodes

def main():
 p=argparse.ArgumentParser();p.add_argument('inputs',nargs='+',type=Path);a=p.parse_args();S=[0]*5
 for f in a.inputs:
    if f.suffix=='.gz':
       with gzip.open(f,'rt') as v:rows=json.load(v)
    else:rows=[dict(source=f.name,evidence=json.loads(f.read_text()))]
    for r in rows:
       z=verify(r['evidence']);print(r['source'],z);S=[a+b for a,b in zip(S,z)]
 print(S)
if __name__=='__main__':main()
