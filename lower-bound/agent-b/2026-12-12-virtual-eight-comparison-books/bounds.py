"""Exact induced-Euler and maximum-cut dynamic programs for the five identical books."""
from itertools import product
from pathlib import Path
import json,base64,zlib
raw=json.loads(Path(__file__).with_name('certificates.json').read_text());D=json.loads(zlib.decompress(base64.b64decode(raw['packed'])));p=D['panel']
H={tuple(f)for f in p['edges']};root=(17,18);N=17;tails=(13,14)
local=[(u,v)for u,v in H if v<N]
adj=[sum(1<<a for a,b in local if b==u)for u in range(N)]
adj0=[sum(1<<i for e in H if u in e for i in e if i!=u and i<N)for u in root]
tailmask=(1<<tails[0])|(1<<tails[1])
pop=int.bit_count
sz=1<<N
IT=[0]*sz
for m in range(1,sz):
 u=m.bit_length()-1;q=m^(1<<u);IT[m]=IT[q]+pop(q&adj[u])
def table(root_subset,bipartite):
 out={}
 for m in range(sz):
    e=0
    if bipartite:
        A=m;B=((1<<N)-1)^m
        e=0
        for u,v in local:e+=((m>>u)^(m>>v))&1
        for i,s in enumerate(root_subset):
            e+=pop(adj0[i]&(B if s else A))
        size=N
    else:
        e=IT[m]+sum(pop(m&adj0[i])for i,s in enumerate(root_subset)if s)
        size=pop(m)
    k=(size,m>>tails[0]&1,m>>tails[1]&1)
    if k not in out or e>out[k][0]:out[k]=(e,m)
 return out
def dp(roots,bipartite):
 T=table(roots,bipartite)
 D={(0,0,0):(0,())}
 for j in range(5):
    F={}
    for (n,a,b),(m,W) in D.items():
        for (n0,a0,b0),(m0,q)in T.items():
            k=(n+n0,a+a0,b+b0);z=m+m0
            if k not in F or z>F[k][0]:F[k]=(z,W+(q,))
    D=F
 best=None
 for (n,a,b),(m,W)in D.items():
    if bipartite:
        n+=2;m+=int(roots[0]!=roots[1])+a*(5-a)+b*(5-b)
        cap=4*n-8
    else:
        n+=sum(roots);m+=int(all(roots))+a*(a-1)//2+b*(b-1)//2
        if n<3:continue
        cap=6*n-12
    row=(m-cap,n,m,W)
    if best is None or row>best:best=row
 return best


def run():
    X=[(a,b) for a in(0,1) for b in(0,1)]
    for roots in X:
        val,n,m,_=dp(roots,False)
        assert val==-3
        print('induced Euler roots',roots,'largest excess',val,'at',n,m)
    cuts=[dp(roots,True)for roots in X]
    assert max(row[2]for row in cuts)==309
    print('whole maximum cut',309,'bipartite planar-sum cap',340)
if __name__=='__main__':run()
