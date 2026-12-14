"""Rebuild and verify the exact 24/128 CNF, with a fresh DRAT proof."""
from pathlib import Path
import argparse,base64,json,itertools as I,zlib,hashlib,subprocess
from pysat.card import CardEnc
from pysat.solvers import Glucose4
def e(a,b):return tuple(sorted((a,b)))
edge=e
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def kuratowski(F):
 A={}
 for u,v in F:
  A.setdefault(u,set()).add(v);A.setdefault(v,set()).add(u)
 branch={u for u in A if len(A[u])!=2}
 assert len(branch)in (5,6)
 H=set();seen=set()
 for u in branch:
  for v in A[u]:
   if e(u,v)in seen:continue
   prev=u;seen.add(e(prev,v))
   while v not in branch:
    nxt,=A[v]-{prev};prev,v=v,nxt
    assert e(prev,v)not in seen;seen.add(e(prev,v))
   assert v!=u and e(u,v)not in H
   H.add(e(u,v))
 assert seen==F
 if len(branch)==5:assert H==K(branch)
 else:
  u=min(branch);X={v for v in branch if e(u,v)in H};Y=branch-X
  assert len(X)==len(Y)==3 and H==join(X,Y)

def logic(E,boxes,reused):
 n=max(v for e in E for v in e)+1
 J={e:i+1 for i,e in enumerate(sorted(E))};nv=len(J);C=[]
 for h in (0,1):
  Z=CardEnc.atmost([(1-2*h)*u for u in J.values()],3*n-6,top_id=nv,encoding=1);nv=Z.nv;C+=Z.clauses
 for B in boxes:
  for a,b in ((0,1),(2,3)):
   u,v=B[a],B[b];S=set(range(n))-(set(B.values())-{u,v})
   for h in (0,1):
    D={v:i+nv+1 for i,v in enumerate(sorted(S))};nv+=len(D)
    C+=[[D[u]],[-D[v]]]
    for (q,r),k in J.items():
     if q not in D or r not in D:continue
     j=(1-2*h)*k
     C += [[-j,-D[q],D[r]],[-j,D[q],-D[r]]]
 
 # Every permutation of the five private fillers of each box is a
 # literal automorphism after removing an interbox comparison, so use
 # a lexicographically sorted orientation-vector representative.
 for B in boxes:
  U=set(B.values());L=[j for e,j in J.items()if set(e)<=U]
  for h in (0,1):
   Z=CardEnc.atmost([(1-2*h)*j for j in L],24,top_id=nv,encoding=1);nv=Z.nv;C+=Z.clauses
  for u,v in zip(range(5,9),range(6,10)):
   X=[J[edge(B[u],B[t])]for t in (0,1,2,3,4)]
   Y=[J[edge(B[v],B[t])]for t in (0,1,2,3,4)]
   for j,(a,b)in enumerate(zip(X,Y)):
    for t in I.product((0,1),repeat=j):
     C.append([-a,b,*[z if not a0 else -z for a0,p in zip(t,zip(X,Y))for z in p]])
 # The other triple of physical comparisons is still complete.
 # A whole-sheet swap always permits its majority to be on sheet 1.
 T=[J[edge(boxes[i][3],boxes[j][3])]for i,j in I.combinations(range(3),2)]
 C.extend([-u,-v]for u,v in I.combinations(T,2))
 # The checked Kuratowski subsets are independent of the previous
 # ownership/majority assumption. Keep only subsets of this reduced graph.
 for K in reused:
  assert K<=E
  kuratowski(K)
  for h in (0,1):C.append([-(1-2*h)*J[e]for e in sorted(K)])
 # A live physical comparison incident at a rail end forbids that
 # end-to-centre path within its own box on the same owner page.
 for B in boxes:
  for a,b in ((0,1),(2,3)):
   u,v=B[a],B[b];S=set(B.values())-{B[j]for j in (0,2,4)if j!=a}
   T=[e for e in E if v in e and not set(e)<=set(B.values())]
   for h in (0,1):
    N={u:nv+k+1 for k,u in enumerate(sorted(S))};nv+=len(N)
    for e in T:
     j=(1-2*h)*J[e];C.extend([[-j,N[u]],[-j,-N[v]]])
    for (x,y),j in J.items():
     if x not in N or y not in N:continue
     d=(1-2*h)*j;C.extend([[-d,-N[x],N[y]],[-d,N[x],-N[y]]])
 return J,C


def unpack(D,key,edges):
 data=zlib.decompress(base64.b85decode(''.join(p.read_text().strip()for p in sorted(D.glob(key+'-*.b85')))))
 size=(len(edges)+7)//8
 assert len(data)%size==0
 out=[]
 for i in range(0,len(data),size):
  m=int.from_bytes(data[i:i+size],'little')
  out.append(frozenset(e for j,e in enumerate(edges)if m>>j&1))
 return out

def run():
 parser=argparse.ArgumentParser()
 parser.add_argument('--out',type=Path,default=Path('proof-output'))
 parser.add_argument('--drat-trim',type=Path,required=True)
 z=parser.parse_args()
 D=Path(__file__).resolve().parent
 d=json.loads((D/'graph.json').read_text())
 E=set(map(tuple,d['edges']))
 B=[{int(u):v for u,v in p.items()} for p in d['boxes']]
 reserve=tuple(d['held'])
 assert d['n']==24 and reserve==(3,10) and len(E)==128
 full={e(Z[u],Z[v])for Z in B for u,v in K(range(10))-{(0,1),(2,3)}}
 full|={e(B[i][v],B[j][v])for i,j in I.combinations(range(3),2)for v in (1,3)}
 assert E==full-{reserve}
 w=d['word9']
 assert len(w)==24 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
 assert w[reserve[0]]==w[reserve[1]]
 edges=sorted(E)
 R=unpack(D,'reused',edges)
 N=unpack(D,'new',edges)
 assert [len(R),len(N)]==[8369,14508] and len(set(R))==len(R)
 J,C=logic(E,B,R)
 seen=set()
 for Q in N:
  if Q not in seen:kuratowski(Q);seen.add(Q)
  for h in (0,1):C.append([-(1-2*h)*J[u]for u in sorted(Q)])
 assert len(seen)==14505 and len(C)==70019
 print('All reused and new Kuratowski subdivisions replay.')
 z.out.mkdir(parents=True,exist_ok=True)
 f=z.out/'open-24-128.cnf'
 p=z.out/'open-24-128.drat'
 f.write_text(f'p cnf {max(abs(v)for q in C for v in q)} {len(C)}\n'+''.join(' '.join(map(str,q))+' 0\n'for q in C))
 assert hashlib.sha256(f.read_bytes()).hexdigest()=='d8500b86e87ac67e9902baa8307511b7ab7905b7e99d0a9311c73fff8384e3f6'
 with Glucose4(bootstrap_with=C,with_proof=True)as sat:
  assert sat.solve() is False
  p.write_text('\n'.join(sat.get_proof())+'\n')
 r=subprocess.run([str(z.drat_trim.resolve()),str(f),str(p)],text=True,capture_output=True,timeout=90)
 print(r.stdout)
 assert 's VERIFIED' in r.stdout

if __name__=='__main__':
 run()
