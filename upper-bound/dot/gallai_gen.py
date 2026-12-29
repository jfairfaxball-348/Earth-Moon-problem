# Enumerate unlabelled Gallai forests with max clique<=6 and max degree<=7.
import itertools as I,subprocess,os
D='/tmp/gallaiforests';os.makedirs(D,exist_ok=True)
def decode(g):
 n=ord(g[0])-63;a=[0]*n
 for k,(i,j)in enumerate((i,j)for j in range(1,n)for i in range(j)):
  if (ord(g[1+k//6])-63)>>(5-k%6)&1:a[i]|=1<<j;a[j]|=1<<i
 return a
def enc(a):
 n=len(a);b=k=0;s=chr(n+63)
 for j in range(1,n):
  for i in range(j):
   b=b*2+(a[i]>>j&1);k+=1
   if k==6:s+=chr(63+b);b=k=0
 if k:s+=chr(63+(b<<(6-k)))
 return s
def canonical(gs):
 if not gs:return []
 data='\n'.join(sorted(gs))+'\n'
 r=subprocess.run(['/tmp/nauty2_8_9/shortg','-q'],input=data.encode(),stdout=subprocess.PIPE,check=True)
 return r.stdout.decode().splitlines()
def attach(a,n,which,v):
 # new block of size n; v old articulation, n-1 new vertices.
 B=[v]+list(range(len(a),len(a)+n-1));b=a+[0]*(n-1)
 edges=I.combinations(B,2)if which=='K'else zip(B,B[1:]+B[:1])
 for x,y in edges:b[x]|=1<<y;b[y]|=1<<x
 if max(x.bit_count()for x in b)<=7:return enc(b)
 return None
con={1:['@']};allF={}
for n in range(1,11):
 if n>1:
  cand=set()
  for size in range(2,n+1):
   types=(['K']if size<=6 else[])+(['C']if size>=5 and size%2 else[])
   for typ in types:
    for g in con[n-size+1]:
     a=decode(g)
     for v in range(len(a)):
      s=attach(a,size,typ,v)
      if s:cand.add(s)
  con[n]=canonical(cand)
 print('connected',n,len(con[n]),flush=True)
 cand=set()
 # All disconnected unions can use a connected component and a forest of smaller order.
 for m in range(1,n):
  for g in con[m]:
   a=decode(g)
   for h in allF[n-m]:
    b=decode(h);cand.add(enc(a+[x<<m for x in b]))
 allF[n]=canonical(cand|set(con[n]))
 print('forest',n,len(allF[n]),flush=True)
 open(f'{D}/con{n}.g6','w').writelines(g+'\n'for g in con[n])
 open(f'{D}/all{n}.g6','w').writelines(g+'\n'for g in allF[n])
