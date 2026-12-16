"""Exact count of rank-9 donor words blocked by the isolated new receiver at site 32."""
import json
from collections import Counter
from pathlib import Path
R=Path(__file__).resolve().parent
def load(f):return json.loads((R/f).read_text())
core=load('../2026-12-15-sparse-dual-receivers/sparse134-donor.json')
d=load('rank9-double-fold-33-176.json')
E=set(map(tuple,core['edges']));EE=set(map(tuple,d['edges']))
olds={e for e in EE if e[1]<29};assert olds-E=={(1,14),(5,16)}
contacts={u for u,v in EE if v==32};assert all(u<29 for u in contacts)
blocks=[set(range(11)),{2,*range(11,19)},{12,*range(19,29)}]
full=511
clique=[0,1,4,5,6,7,8];fix=dict(zip(clique,range(7)))
assert all(len({u,v}&set(clique))==1 for u,v in olds-E)
def witness(u,v): return tuple(sorted((u,v)))

def local(U,pin,ban,probe):
    N={v:[u for u in U if witness(u,v)in E]for v in U}
    r=set(U)-pin.keys(); adj={u:full^ban.get(u,0)for u in U};w=dict(pin);res=Counter();f=0
    for u,c in pin.items():
        assert adj[u] & (1<<c)
        if u in contacts:f|=1<<c
        for v in N[u]:adj[v]&=full^(1<<c)
    def fwd(S,mask):
        if not S:
            res[(tuple(w[u]for u in probe),mask)]+=1
            return
        v=min(S,key=lambda u:(adj[u].bit_count(),-len(N[u]),u)); A=S-{v};B=A.intersection(N[v]);z=adj[v]
        while z:
            k=z&-z;z^=k;w[v]=k.bit_length()-1
            visible=[u for u in B if adj[u]&k]
            for u in visible:adj[u]^=k
            fwd(A,mask|(k if v in contacts else 0))
            for u in visible:adj[u]^=k
    fwd(r,f);return res

A=local(blocks[0],fix,{},(0,2))
Cs=[]
for i in range(2):
    z=local(blocks[2],{12:0},{21:1<<i},())
    Cs.append({m:v for (p,m),v in z.items()})
CZ={}
def right_marginal(q11,q12):
    k=q11,q12
    if k in CZ:return CZ[k]
    mark=int(q11!=q12)
    perm=[q12]+([q11]if mark else [])
    perm += [i for i in range(9)if i not in perm]
    G=[0]*512
    for m,v in Cs[mark].items():
        h=sum(1<<perm[i]for i in range(9)if m>>i&1);G[h]+=v
    total=sum(G)
    for k0 in range(9):
        b=1<<k0
        for m in range(512):
            if not m&b:G[m]+=G[m|b]
    CZ[k]=total,G
    return total,G
BB={}
pass_old=both=0
for ((a,b),m),v in A.items():
    k=a,b
    if k not in BB:
        BB[k]=local(blocks[1],{2:b},{18:1<<a,14:1<<fix[1],16:1<<fix[5]},(11,12))
    for ((c,e),h),z in BB[k].items():
        total,F=right_marginal(c,e);pass_old+=v*z*total;both+=v*z*F[511^(m|h)]
assert pass_old==907169760000 and both==11350886400
print('isolated receiver sites',sorted(contacts))
print('donor partitions satisfying both added old edges:',pass_old//2)
print('partitions satisfying both added old edges but blocked by the isolated receiver:',both//2)
