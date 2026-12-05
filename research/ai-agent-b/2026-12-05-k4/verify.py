"""Independent formal replay for bounded K4 bank blowups, weights 1..7."""
import argparse,gzip,itertools,json,subprocess,time
from collections import Counter,defaultdict
from pathlib import Path
from audit_literal_k9_links import check
def edge(a,b):return (a,b) if a<b else (b,a)

W=tuple(range(1,8));K=list(itertools.combinations(range(4),2))
M={w:tuple(x for x in range(512) if x.bit_count()==w) for w in W}
Y={(a,b):[sum(1<<j for j,v in enumerate(M[b]) if not u&v) for u in M[a]] for a,b in itertools.product(W,repeat=2) if a+b<=8}
TR=list(itertools.combinations(range(4),3))
CY=set()
for k in (3,4):
 for a in itertools.permutations(range(4),k):
  CY.add(tuple(sorted(K.index(edge(a[i],a[(i+1)%len(a)])) for i in range(k))))
def step(a,b,x):
    z=0
    while x:
        q=x&-x;x^=q;z|=Y[a,b][q.bit_length()-1]
    return z

def palette(c,a,b,X):
    t=[(c&v).bit_count() for i,v in enumerate(M[b]) if X>>i&1]
    assert set(t)==set(range(min(t),max(t)+1));return (min(t),max(t))

def paths(a,b):
    c=(1<<a)-1;B=defaultdict(list)
    def make(p,mp):
        if len(p)>1 and p[-1]==b:
            I=palette(c,a,b,mp)
            if I!=(max(0,a+b-9),min(a,b)):
                parts=p[1:-1];ok=True
                for i in range(len(parts)):
                    for j in range(i+1,len(parts)+1):
                        q=parts[i:j]
                        if sum(q)<3:continue
                        e=sum(u*v for u,v in zip(q,q[1:]))
                        if e>4*sum(q)-8 or e+sum(w*(w-1)//2 for w in q)>6*sum(q)-12:ok=False;break
                    if not ok:break
                if ok:
                    vals=[]
                    for f in (lambda x:4*x,lambda x:6*x-x*(x-1)//2):
                        for u,v in itertools.product((0,1),repeat=2):
                            vals.append(min(sum(w*f(q) for w,q in zip(l,parts))-sum(x*y*s*t for x,y,s,t in zip(p,p[1:],(u,*l),( *l,v)))
                                            for l in itertools.product((0,1),repeat=len(parts))))
                    B[I,int(len(p)==2)].append((p,vals))
        if len(p)<8:
            for q in W:
                if p[-1]+q<=8 and (len(p)<2 or sum(p[-2:])+q>=10):make((*p,q),step(p[-1],q,mp))
    make((a,),1<<M[a].index(c))
    return B

def direct_vector(w,D,B):
    E=[i for i,(u,v) in enumerate(K) if D[i] and u in B and v in B]
    H={i:set(K[i]) for i in E}
    tri=[{i for i in E if H[i]<=set(C)} for C in TR if set(C)<=B and sum(H[i]<=set(C) for i in E)==3]
    full=sum(w[K[i][0]]*w[K[i][1]] for i in E)
    if not tri:return 0
    keep=max(sum(w[K[i][0]]*w[K[i][1]] for i in J)
             for p in range(len(E)+1) for J in itertools.combinations(E,p) if all(not T<=set(J) for T in tri))
    return full-keep

def main():
 p=argparse.ArgumentParser();p.add_argument('folder');p.add_argument('--seconds',type=int,default=75);a=p.parse_args();o=Path(a.folder);end=time.monotonic()+a.seconds
 R=json.loads(gzip.decompress((o/'status.json.gz').read_bytes()));assert R['state']=='finished' and not R['raw']
 hits={};notes=Counter()
 for z in json.loads(gzip.decompress((o/'obstructions.json.gz').read_bytes())):
    check(z)
    hits[tuple(z['weights']),tuple(tuple(x) for x in z['quotient'])]=z['literal_obstruction']['kind']
 a0=[]
 for ai in W:
    X={(ai,1<<M[ai].index((1<<ai)-1))}
    for j in range(8):X={(b,step(a,b,t)) for a,t in X for b in W if a+b<=8}
    assert all(t==(1<<len(M[b]))-1 for b,t in X)
 C={(a,b):paths(a,b) for a,b in itertools.combinations_with_replacement(W,2)}
 store=defaultdict(list)
 for L in subprocess.check_output(['./k4_colour_multisets','wide'],text=True).splitlines():
    a,b=L.split();store[tuple(map(int,a))].append(b)
 assert len(R['scopes'])==210
 for scope in R['scopes']:
    w=tuple(scope['weights']);L=[C[w[a],w[b]] for a,b in K];Q=store[w];d=Counter()
    validity=[{p:sum(1<<i for i,y in enumerate(Q) if p[0][0]<=int(y[j])<=p[0][1]) for p in F} for j,F in enumerate(L)]
    sums=[]
    for B0 in itertools.chain.from_iterable(itertools.combinations(range(4),j) for j in range(1,5)):
      B=set(B0);wt=sum(w[i] for i in B)
      if wt<3:continue
      sums.append((B,[2*(u in B)+(v in B) for u,v in K],4*wt,sum(6*w[i]-w[i]*(w[i]-1)//2 for i in B)))
    cost=[{p:[max(z[1][i] for z in F[p]) for i in range(8)] for p in F} for F in L]
    pen={}
    for J in itertools.product(*(sorted(q) for q in L)):
      if time.monotonic()>end:
       (o/'wide-replay.json').write_text(json.dumps({'state':'budget','scopes':a0,'stats':dict(notes)},indent=2));return
      d['profiles']+=1
      z=(1<<len(Q))-1
      for i,t in enumerate(J):z&=validity[i][t]
      if z:d['proper9_profiles']+=1;continue
      d['non9_profiles']+=1;D=tuple(z[1] for z in J)
      if D not in pen:
        E={edge(u,v) for i,(u,v) in enumerate(K) if D[i]}
        if any(sum(w[i] for i in B)>=9 and all(e in E for e in itertools.combinations(B,2)) for B in TR):pen[D]=None
        else:pen[D]=[direct_vector(w,D,B) for B,*_ in sums]
      if pen[D] is None:d['clique9_profiles']+=1;continue
      V=[v[x] for v,x in zip(cost,J)]
      caps=[(A+t,E) for t,(_,_,A,E) in zip(pen[D],sums)]
      def bad(V):
       return any(A+sum(v[k] for v,k in zip(V,I))<8 or E+sum(v[4+k] for v,k in zip(V,I))<12 for (_,I,_,_), (A,E) in zip(sums,caps))
      if bad(V):d['relaxed_budget_exclusion']+=1;continue
      d['unsettled_profiles']+=1
      for G in itertools.product(*(x[p] for x,p in zip(L,J))):
        d['literal_thread_choices']+=1
        if bad([z for _,z in G]):d['literal_geometry_budget']+=1;continue
        threads=[x[0] for x in G]
        if any(sum(w[i] for i in set().union(*(set(K[j]) for j in C)))+sum(sum(threads[j][1:-1]) for j in C)>9*(sum(len(threads[j])-1 for j in C)//2)
               for C in CY if sum(len(threads[j])-1 for j in C)%2):
          d['odd_cycle_geometry']+=1;continue
        X=list(w);E=set()
        for (i,j),q in zip(K,threads):
          U=[i,*range(len(X),len(X)+len(q)-2),j];X.extend(q[1:-1]);E.update(edge(a,b) for a,b in zip(U,U[1:]))
        if any(X[i]+sum(X[v if u==i else u] for u,v in E if i in (u,v))<=9 for i in range(4)):
          d['reducible_branch']+=1;continue
        d['open_literal_threads']+=1
        name=hits.get((tuple(X),tuple(sorted(E))))
        assert name is not None
        d['literal_rejected']+=1;d[name]+=1
    assert dict(d)==scope['stats'],(w,d,scope['stats'])
    notes.update(d);a0.append({'weights':w,'stats':dict(d)})
 (o/'wide-replay.json').write_text(json.dumps({'state':'verified','scopes':a0,'stats':dict(notes)},indent=2))
if __name__=='__main__':main()
