"""Independent semantic replay: direct palette-bank layouts on a triangular prism."""
import argparse,gzip,itertools,json
from pathlib import Path
from boolean_solver import Solver
from thread_palette import paths

def edge(u,v):return (u,v) if u<v else (v,u)
E=tuple(sorted([*itertools.combinations(range(3),2),*itertools.combinations(range(3,6),2),*((i,i+3) for i in range(3))]))
tri=[[E.index(z) for z in itertools.combinations(T,2)] for T in (list(range(3)),list(range(3,6)))]
P={e:i for i,e in enumerate(E)}

def canon(w):
   a,b=w[:3],w[3:];c=[]
   for p in itertools.permutations(range(3)):
      u=tuple(a[i] for i in p);v=tuple(b[i] for i in p);c.extend((u+v,v+u))
   return min(c)

def classes(a,b):
   R=[]
   for (iv,d),L in paths(a,b).items():
      for p,coef in L:
         cost=2*sum(p[1:-1])-9*(len(p)-1)
         R.append((iv,d,(len(p)-1)%2,coef,cost,p))
   def desc(x,y):
      return x[1:3]==y[1:3] and x[0][0]>=y[0][0] and x[0][1]<=y[0][1] and x[4]<=y[4] and all(a>=b for a,b in zip(x[3],y[3]))
   K=[]
   for q in R:
      if any(desc(x,q) for x in K):continue
      K=[x for x in K if not desc(q,x)];K.append(q)
   return K

def verify(w,records,M,tmo):
   Q=[M[w[u],w[v]] for u,v in E]
   out=[];q=0
   for L in Q:
       out.append(tuple(range(q+1,q+1+len(L))));q+=len(L)
   cycles=set()
   for m in range(3,7):
      for A in itertools.permutations(range(6),m):
          Z=[edge(A[i],A[(i+1)%m]) for i in range(m)]
          if all(z in P for z in Z):cycles.add(tuple(sorted(P[z] for z in Z)))
   cycles=sorted(cycles);mx=q+9+2+sum(map(len,cycles))
   with Solver(mx,timeout_ms=tmo,choice_groups=out) as s:
      for R in out:
          s.clause(list(R))
          if len(R)>1:s.bound(list(R),1)
      odd=list(range(q+1,q+10));tri_flag=[q+10,q+11];aux=q+11
      for O,L,R in zip(odd,Q,out):
          B=[i for i,x in zip(R,L) if x[2]]
          s.clause([-O,*B])
          for i in B:s.clause([-i,O])
      for j,G in enumerate(tri):
          Z=[next((i for i,x in zip(out[t],Q[t]) if x[1]),None) for t in G]
          d=tri_flag[j]
          if None in Z:s.clause([-d]);continue
          for v in Z:s.clause([-d,v])
          s.clause([d,*[-i for i in Z]])
          if sum(w[3*j:3*j+3])>=9:s.clause([-d])
      for C in cycles:
          p=None
          for t in C:
              q=odd[t];aux+=1;x=aux
              if p is None:s.clause([-q,x]);s.clause([q,-x])
              else:
                  for a,b in itertools.product((0,1),repeat=2):
                      s.clause([(-p if a else p),(-q if b else q), (x if a^b else -x)])
              p=x
          K=set().union(*(set(E[i]) for i in C));cap=-2*sum(w[i] for i in K)
          v=[p];co=[9]
          for i in C:
              if not Q[i]:continue
              m=min(x[4] for x in Q[i]);cap-=m
              for z,x in zip(out[i],Q[i]):
                  if x[4]>m:v.append(z);co.append(x[4]-m)
          if cap<0:s.clause([])
          else:s.weight_max(v,co,cap)
      assert aux==mx
      for B in range(1,64):
         A=[i for i in range(6) if B>>i&1]
         for geo in (0,1):
             k=8-4*sum(w[v] for v in A) if not geo else 12-sum(6*w[v]-w[v]*(w[v]-1)//2 for v in A)
             v=[];c=[]
             for i,(u,z) in enumerate(E):
                 j=2*(u in A)+(z in A)+4*geo
                 if not Q[i]:continue
                 h=min(q[3][j] for q in Q[i]);k-=h
                 for p,x in zip(out[i],Q[i]):
                     if x[3][j]>h:v.append(-p);c.append(x[3][j]-h)
             if not geo:
                 for j,T in enumerate(tri):
                     if set(range(3*j,3*j+3))<=set(A):
                         v.append(-tri_flag[j]);c.append(min(w[E[i][0]]*w[E[i][1]] for i in T))
             if k>sum(c):s.clause([])
             elif k>0:s.weight_max(v,c,sum(c)-k)
      for palette in records:
         assert len(palette)==6 and all(0<=b<512 and b.bit_count()==x for b,x in zip(palette,w))
         q=[]
         for i,(u,v) in enumerate(E):
            z=(palette[u]&palette[v]).bit_count()
            q.extend(x for x,t in zip(out[i],Q[i]) if not t[0][0]<=z<=t[0][1])
         s.clause(sorted(q))
      return s.solve()[0]

def main():
    p=argparse.ArgumentParser();p.add_argument('evidence');p.add_argument('--ms',type=int,default=24000);a=p.parse_args()
    T=tuple(range(3,6));U=json.loads(gzip.decompress(Path(a.evidence).read_bytes()))
    S={canon(w) for w in itertools.product(T,repeat=6)}
    assert len(U)==len(S) and {tuple(x['weights']) for x in U}==S
    M={(x,y):classes(x,y) for x,y in itertools.product(T,repeat=2)}
    N=0
    for case in U:
        w=tuple(case['weights']);result=verify(w,case['palettes'],M,a.ms)
        if result!='UNSAT':raise SystemExit(f'{w}: {result}; a scope remains unverified')
        N+=1
    print(f'VERIFIED: {N} prism weight scopes')
if __name__=='__main__':main()
