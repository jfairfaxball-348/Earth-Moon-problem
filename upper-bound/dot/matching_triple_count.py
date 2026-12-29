from math import comb
from functools import lru_cache
def C(n,k): return comb(n,k) if n>=k else 0
items=[]
for a in range(6):
    if a:
        items.append((a,int(a==5),C(a,3),(a,-1)))
    for b in range(a+1):
        if a==b==5 or a+b==0: continue
        items.append((a+b,int(a==5),C(a,3)+C(b,2)*(7-a),(a,b)))
@lru_cache(None)
def dfs(s,f,i):
    if s==0:return 0,{()}
    if i==len(items):return -999,set()
    # optional type repeated, sorted by index
    w,c,z,tag=items[i]
    best,plans=dfs(s,f,i+1)
    if w<=s and c<=f:
        alt,suffix=dfs(s-w,f-c,i)
        alt+=z
        aug={tuple(sorted((tag,)+p)) for p in suffix}
        if alt>best:best,plans=alt,aug
        elif alt==best:plans=plans|aug
    return best,plans
expected=[0,0,0,1,5,10,13,13,22,22,22,23,27,32,35]
for s,ex in enumerate(expected):
    v,plans=dfs(s,1,0)
    print(s,v,len(plans),plans if s==14 else '')
    assert v==ex
    if s==14:assert plans=={((3,3),(4,4))}
