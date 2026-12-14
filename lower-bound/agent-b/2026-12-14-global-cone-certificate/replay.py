import hashlib,itertools as I,collections,subprocess,sys
from pathlib import Path
from pysat.solvers import Cadical195
from pysat.card import CardEnc

def edge(a,b):return tuple(sorted((a,b)))
e=edge
def clique(A):return set(I.combinations(sorted(A),2))
def cross(A,B):return {e(a,b)for a,b in I.product(A,B)}
def donor(k):
 B=[list(range(8*i,8*i+8))for i in range(k)];F=set().union(*(clique(z)for z in B));M=list(range(8*k))
 for l in range(k-1):
  r,a=B[l][2:4];s,b=B[l+1][:2];F-={edge(M[r],M[a]),edge(M[s],M[b])}
  F={edge(M[r]if u==M[s]else u,M[r]if v==M[s]else v)for u,v in F};M=[M[r]if x==M[s]else x for x in M];F.add(edge(M[a],M[b]))
 a,b=M[B[0][4]],M[B[-1][4]];F={edge(a if u==b else u,a if v==b else v)for u,v in F};M=[a if x==b else x for x in M]
 J={v:i for i,v in enumerate(sorted({u for z in F for u in z}))}
 return {edge(J[u],J[v])for u,v in F},J[a],[[J[M[v]]for v in R]for R in B],len(J)

F,v,B,n0=donor(5)
r,x=n0,n0+1
V=set(range(n0+2))
E=F|cross(range(n0),[r,x]);rv=e(r,v);vx=e(v,x)
assert (len(V),len(E),v)==(37,206,4)

def build_global(d,h):
 n=d['n'];V=list(range(n));v,r,x=[d[k]for k in ('guard','inlet','reader')];rv=edge(r,v);vx=edge(v,x);E={tuple(e)for e in d['edges']};X={e:i+1 for i,e in enumerate(sorted(E))};Y={v:len(X)+i+1 for i,v in enumerate(V)};nv=len(X)+len(V);C=[[Y[r]],[-Y[x]],[(1-2*h)*X[rv]],[X[vx]]]
 Z=[Y[u]for u in V if u not in (r,x,v)];C+=[Z,[-z for z in Z]]
 for e,j in X.items():
  a,b=e
  if v not in e:C.extend([[-j,Y[a],-Y[b]],[-j,-Y[a],Y[b]]])
 U=set(V)-{r,x,v};G={a:{b for b in U if edge(a,b)in E}for a in U}
 for a,b in I.combinations(sorted(U),2):
  for p,q,t in I.combinations(sorted(G[a]&G[b]),3):
   z=[-Y[a],-Y[b],Y[p],Y[q],Y[t]];C+=[z,[-u for u in z]]
 B=[]
 for j in range(2):
  P=E-({vx}if j else set());row={}
  for t in I.combinations(V,3):
   if not clique(t)<=P:continue
   nv+=1;row[t]=nv
  L=collections.defaultdict(list)
  for t,i in row.items():
   for e in clique(t):
    L[e].append(i)
    if e!=rv:C.append([-i,(1-2*j)*X[e]])
  for e in sorted(P):
   W=L[e];lit=None if e==rv else (1-2*j)*X[e]
   if len(W)<2:C.append([] if lit is None else [-lit]);continue
   F=CardEnc.equals(lits=W,bound=2,top_id=nv,encoding=1);nv=F.nv
   C.extend(F.clauses if lit is None else [q+[-lit]for q in F.clauses])
  L=[(1-2*j)*X[e]for e in sorted(P)if e!=rv]
  F=CardEnc.equals(lits=L,bound=3*n-10+3*j,top_id=nv,encoding=1);nv=F.nv;C+=F.clauses
  for u in V:
   L=[(1-2*j)*X[e]for e in sorted(P)if u in e and e!=rv]
   F=CardEnc.atleast(lits=L,bound=2+j-(u in rv),top_id=nv,encoding=1);nv=F.nv;C+=F.clauses
  B.append((set(V),row))
 return X,Y,C,B
def verify():
    output=Path(sys.argv[1]) if len(sys.argv)>1 else Path('certificates')
    output.mkdir(exist_ok=True,parents=True)
    drat=sys.argv[2] if len(sys.argv)>2 else 'drat-trim'
    data=dict(n=len(V),inlet=r,reader=x,guard=v,edges=sorted(E))
    for h in (0,1):
        _,_,C,_=build_global(data,h)
        p=output/f'orientation-{h}.cnf'
        n=max(abs(i)for l in C for i in l)
        p.write_text(f'p cnf {n} {len(C)}\n'+'\n'.join(' '.join(map(str,z))+' 0'for z in C)+'\n')
        print(h,len(C),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
        with Cadical195(bootstrap_with=C,with_proof=True) as s:
            status=None
            while status is None:
                s.conf_budget(7000)
                status=s.solve_limited()
            assert status is False
            Q=s.get_proof()
        q=output/f'orientation-{h}.drat'
        q.write_text('\n'.join(Q)+'\n0\n')
        result=subprocess.run([drat,str(p),str(q)],stdout=subprocess.PIPE,text=True)
        assert result.returncode==0 and 's VERIFIED' in result.stdout,result.stdout[-1200:]
        print('verified',h,hashlib.sha256(q.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':verify()
