"""Independent verifier of complete K3,3 palette-thread profile data."""
import argparse,gzip,itertools,json,subprocess,time
from collections import Counter,defaultdict
from pathlib import Path
from thread_palette import paths, W, M, step
from audit_literal_k9_links import check
def edge(a,b):return (a,b) if a<b else (b,a)

def real_left(A):
    a,b,c=A;x=(1<<a)-1;D={}
    for y,z in itertools.product(M[b],M[c]):
        s=tuple(t.bit_count() for t in (x&y,x&z,y&z,x&y&z))
        D.setdefault(s,(x,y,z))
    return list(D.values())

def all_cols(A,b,P,L):
    # Represent each reachable triple of overlaps by a bit.
    masks=[]
    for p,q,r in L:
       ty={(p&x).bit_count()*64+(q&x).bit_count()*8+(r&x).bit_count() for x in M[b]}
       masks.append(sum(1<<x for x in ty))
    V=[]
    F=[P[a,b] for a in A]
    for I in itertools.product(*(sorted(p) for p in F)):
        J=sum(1<<(x*64+y*8+z) for x,y,z in itertools.product(*(range(l,h+1) for l,h in I)))
        U=sum(1<<i for i,m in enumerate(masks) if m&J)
        V.append((I,U,[sum(F[i][r][1][k*4+2*((l>>i)&1)+q] for i,r in enumerate(I))
                         for k in (0,1) for l in range(8) for q in (0,1)]))
    return V
def main():
 p=argparse.ArgumentParser();p.add_argument('folder');p.add_argument('--seconds',type=int,default=210);a=p.parse_args()
 O=Path(a.folder);end=time.monotonic()+a.seconds
 R=json.loads(gzip.decompress((O/'status.json.gz').read_bytes()));assert R['state']=='finished' and not R['retained']
 lo=min(min(min(s['left']),min(s['right'])) for s in R['scopes']);hi=max(max(max(s['left']),max(s['right'])) for s in R['scopes'])
 W0=tuple(range(lo,hi+1));U=list(itertools.combinations_with_replacement(W0,3));all_scopes=set(itertools.combinations_with_replacement(U,2))
 assert {(tuple(s['left']),tuple(s['right'])) for s in R['scopes']}==all_scopes and len(R['scopes'])==len(all_scopes)
 obstructions={}
 for x in json.loads(gzip.decompress((O/'obstructions.json.gz').read_bytes())):
     check(x)
     obstructions[tuple(x['weights']),tuple(tuple(v) for v in x['quotient'])]=x['literal_obstruction']['kind']
 # Test vacuity of an eight-edge path without relying on any
 # formulas for overlap bounds.
 for a in W0:
    Z={(a,1<<M[a].index((1<<a)-1))}
    for j in range(8):Z={(b,step(a,b,v)) for a,v in Z for b in W0 if a+b<=8}
    assert all(v==(1<<len(M[b]))-1 for b,v in Z)
 # Use raw palette sets and brute subset sums from independent
 # path replay. Merge equivalent path lengths into one interval.
 P={}
 for x,y in itertools.product(W0,repeat=2):
    B=defaultdict(list)
    for (I,_),L in paths(x,y).items():
       B[I].extend(L)
    P[x,y]={I:(L,[max(v[j] for _,v in L) for j in range(8)]) for I,L in B.items()}
 cache={};L={};done=[];tot=Counter()
 def save(s):(O/'independent-k33-replay.json').write_text(json.dumps({'state':s,'scopes':len(done),'stats':dict(tot)},indent=2))
 for S in R['scopes']:
    if end-time.monotonic()<2:save('budget');return
    A,B=map(tuple,(S['left'],S['right']));W1=A+B
    if A not in L:L[A]=real_left(A)
    for w in B:
        if (A,w) not in cache:cache[A,w]=all_cols(A,w,P,L[A])
    C=[cache[A,w] for w in B]
    lines=[' '.join(map(str,W1))]
    for D in C:
       lines.append(str(len(D)))
       lines.extend(' '.join(map(str,[m&((1<<64)-1),m>>64,*v])) for _,m,v in D)
    Z=subprocess.run(['./verify_k33_scan'],input='\n'.join(lines)+'\n',text=True,capture_output=True,check=True,timeout=max(3,end-time.monotonic())).stdout
    for l in Z.splitlines():
       t,*N=l.split();z=list(map(int,N))
       if t=='C':
          assert z==S['counts'],(S,z)
          for k,w in zip(('profiles','proper9','relaxed_geometry','unsettled_profiles'),z):tot[k]+=w
          continue
       assert t=='X'
       I=[C[i][v][0] for i,v in enumerate(z)]
       P0=[P[A[i],B[j]][q][0] for j,C0 in enumerate(I) for i,q in enumerate(C0)]
       V=[(i,3+j) for j in range(3) for i in range(3)]
       for G in itertools.product(*P0):
          tot['literal_choices']+=1
          invalid=False
          for m in range(1,64):
             K=[W1[i] for i in range(6) if m>>i&1]
             if sum(K)<3:continue
             c=[2*((m>>x)&1)+((m>>y)&1) for x,y in V]
             if 4*sum(K)+sum(q[1][v] for q,v in zip(G,c))<8 or sum(6*x-x*(x-1)//2 for x in K)+sum(q[1][4+v] for q,v in zip(G,c))<12:
                invalid=True;break
          if invalid:tot['literal_budget']+=1;continue
          X=list(W1);F=set()
          for (u,v),(q,_) in zip(V,G):
             Y=[u,*range(len(X),len(X)+len(q)-2),v]
             X.extend(q[1:-1]);F.update(edge(a,b) for a,b in zip(Y,Y[1:]))
          if any(X[i]+sum(X[u if v==i else v] for u,v in F if i in (u,v))<=9 for i in range(6)):
             tot['reducible_branch']+=1;continue
          tot['literal_pass']+=1
          k=obstructions[(tuple(X),tuple(sorted(F)))]
          tot[k]+=1;tot['literal_excluded']+=1
    done.append((A,B))
    if len(done)%100==0:save('running')
 assert dict(tot)==R['stats'],(R['stats'],dict(tot))
 save('verified')
if __name__=='__main__':main()
