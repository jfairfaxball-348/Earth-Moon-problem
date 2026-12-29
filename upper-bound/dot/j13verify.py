#!/usr/bin/env python3
# Independent list proof generator/replay for remaining order22 J13 cases.
import itertools as I,json,glob,sys,subprocess,hashlib,tempfile,os
E=[p for p in I.combinations(range(9),2) if p[0]<5]
def exterior(R,H):
 m=[0]*9;G=set()
 for k,(u,v) in enumerate(E):
  if R>>k&1:m[u]+=1;m[v]+=1
  else:G.add((u,v))
 f=[min(7,m[u]+(H>>u&1)+(2 if u>=5 else -1)) for u in range(9)]
 return G,m,f
def check_map():
 C=[list(map(int,l.split()[:3])) for l in open('/tmp/j13cases42.txt')]
 M=json.load(open('/tmp/j42listmap.json'));U=json.load(open('/tmp/j42listunique.json'))
 assert len(M)==len(C)
 assert set(i for row in M for i in row)==set(range(len(U)))
 perms=list(I.permutations(range(5)));cache={}
 for k,((r,R,H),row) in enumerate(zip(C,M)):
  G,m,_=exterior(R,H);f0=[min(6,m[u]+(H>>u&1)-1) for u in range(5)]
  for index,t in enumerate((-1,5,6,7,8)):
   f=f0 if t<0 else f0+[min(5,1+(H>>t&1)+m[t])]
   GG={p for p in G if p[1]<5}
   if t>=0:GG|={(u,5) for u in range(5) if (u,t) in G}
   n=len(f);wantf,wantz=U[row[index]];assert len(wantf)==n
   zz=sum(1<<i for i,p in enumerate(I.combinations(range(n),2)) if p in GG)
   key=tuple(f),zz,row[index]
   if key not in cache:
    wantG={p for i,p in enumerate(I.combinations(range(n),2)) if wantz>>i&1}
    good=False
    for p in perms:
     perm=p+((5,) if t>=0 else ())
     if any(wantf[v]!=f[perm[v]] for v in range(n)):continue
     if all(((a,b) in wantG)==(tuple(sorted((perm[a],perm[b]))) in GG) for a,b in I.combinations(range(n),2)):
      good=True;break
    assert good,(k,index,f,zz,wantf,wantz)
    cache[key]=1
 print('map verified',len(C),len(U),len(cache),file=sys.stderr,flush=True)
def raw_cases():
 C=[l.split() for l in open('/tmp/j13cases43.txt')]
 D={r['i']:r for f in glob.glob('/tmp/j13rawlist/*.jsonl') for l in open(f) for r in [json.loads(l)]}
 R={r['i']:r for l in open('/tmp/j13repairlist.jsonl') for r in [json.loads(l)]}
 assert len(D)==len(C)==4484 and len(R)==188
 out=[]
 for i,row in enumerate(C):
  r,M,H=map(int,row[:3]);G,m,f=exterior(M,H);A=D[i]
  assert (A['r'],A['R'],A['H'],A['profiles'])==(r,M,H,row[3:])
  if max(f)>=7:
   assert A['status']=='EMPTY_LIST' and f.count(7)==1 and f[5]==7
   # all repaired profiles are exactly the independently studied J43 z<=1 or J44 z0.
   for p in row[3:]:
    e,j,z=map(int,p.split(':'));assert (j==43 and z<=1) or (j==44 and z==0)
   f[5]=6;A=R[i]
  else:assert i not in R
  assert A['status']=='ALL_COLOURABLE' and A['f']==f
  out.append((G,7,f,A))
 return out
def special_cases():
 C=json.load(open('/tmp/j42listunique.json'));D={r['i']:r for path in glob.glob('/tmp/j42raw/*.jsonl') for l in open(path) for r in [json.loads(l)]}
 assert len(D)==len(C)==3911
 out=[]
 for i,(f,z) in enumerate(C):
  A=D[i];assert A['f']==f and A['z']==z
  if max(f)>=6:
   assert A['status']=='EMPTY_LIST' and i in (4,5,6)
   out.append(None);continue
  assert A['status']=='ALL_COLOURABLE'
  G={p for k,p in enumerate(I.combinations(range(len(f)),2)) if z>>k&1}
  out.append((G,6,f,A))
 return out
def formula(G,k,f,A):
 n=len(f);C=[]
 def var(v,c):return k*v+c+1
 for v,z in enumerate(f):
  L=[var(v,c) for c in range(k)]
  if z<k:C.extend(tuple(-x for x in S) for S in I.combinations(L,z+1))
  if z>0:C.extend(tuple(S) for S in I.combinations(L,k-z+1))
 row=A['fixedrow'];assert 0<=row<n
 C.extend((var(row,c) if c<f[row] else -var(row,c),) for c in range(k))
 for p in A['parts']:
  assert len(p)==n and set(p)==set(range(max(p)+1)) and all(p[a]!=p[b] for a,b in G)
  for P in I.permutations(range(k),max(p)+1):
   if P[p[row]]>=f[row]:C.append(tuple(var(v,P[p[v]]) for v in range(n)))
 return f'p cnf {n*k} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C)
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='map':check_map();sys.exit()
 C=raw_cases() if mode=='raw' else special_cases();lo,hi=map(int,sys.argv[2:4])
 for i in range(lo,min(hi,len(C))):
  if C[i] is None:print(i,'DIRECT_EXCEPTION',flush=True);continue
  cnf=formula(*C[i])
  with tempfile.TemporaryDirectory(prefix='j13cert-') as d:
   a=d+'/a.cnf';b=d+'/a.drat';open(a,'w').write(cnf)
   ca=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','--no-binary',a,b],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert ca.returncode==20,(i,ca.returncode)
   dr=subprocess.run(['/tmp/drat-trim-master/drat-trim',a,b],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert dr.returncode==0 and b's VERIFIED' in dr.stdout,(i,dr.stdout[-500:])
   print(i,'VERIFIED',hashlib.sha256(cnf.encode()).hexdigest(),hashlib.sha256(open(b,'rb').read()).hexdigest(),len(cnf),os.path.getsize(b),flush=True)
