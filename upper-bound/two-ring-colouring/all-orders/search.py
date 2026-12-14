from sphere import triangulation
from itertools import combinations
import random, json
rng=random.Random(143911)
def permute(P):
    n=len(P)
    f=list(range(n))
    rng.shuffle(f)
    for x in range(n):
        if (x<12 and f[x]<12) or any(f[b] in P[f[x]] for b in P[x]):
            for _ in range(150):
                y=rng.randrange(n)
                if y==x or y in P[x] or (x<12 and f[y]<12) or (y<12 and f[x]<12):continue
                if not any(f[b] in P[f[y]] for b in P[x]) and not any(f[b] in P[f[x]] for b in P[y]):
                    f[x],f[y]=f[y],f[x]
                    break
            else:return
    inv={x:i for i,x in enumerate(f)}
    Q=[{inv[y] for y in P[x]} for x in f]
    H=[p|q for p,q in zip(P,Q)]
    R=H[0]
    if any(len(H[x])!=12 or len(H[x]&R)!=2 for x in R):return
    def cycle(verts):
        s=[min(verts)]
        while len(s)<len(verts):
            s.append(min((H[s[-1]]&verts)-set(s)))
        return s
    a,b=cycle(P[0]),cycle(Q[0])
    return f,H,a,b
def extend(H,colors,cap):
    C=dict(colors)
    cand=set(range(len(H)))-C.keys()
    palette=set(range(cap))
    while cand:
        x=max(cand,key=lambda v:(len({C[y] for y in H[v] if y in C}),len(H[v]),-v))
        opt=palette-{C[y] for y in H[x] if y in C}
        if not opt:return
        C[x]=min(opt)
        cand.remove(x)
    return C
def lock(H,a,b):
    R=set(a+b)
    idx={x:i for i,x in enumerate(a+b)}
    follow={x:cycle[(i+1)%len(cycle)] for cycle in (a,b) for i,x in enumerate(cycle)}
    W={x:H[x]-R-{0} for x in R}
    nodes=set.union(*W.values())
    pal=set(range(11))
    adj={x:H[x]&nodes for x in nodes}
    options={x:set(pal) for x in nodes}
    for x,y in follow.items():
        assert len(W[x])==9
        for z in W[x]:
            adj[z]|=W[x]-{z}
            options[z]-={idx[x],idx[y]}
    budget=3000
    def solve():
        nonlocal budget
        if not options:return {}
        budget-=1
        if budget<0:return None
        x=min(options,key=lambda v:(len(options[v]),-len(adj[v]&options.keys()),v))
        opts=options.pop(x)
        for c in sorted(opts):
            ns=[y for y in adj[x] if y in options and c in options[y]]
            for y in ns:options[y].remove(c)
            if all(options[y] for y in ns):
                sol=solve()
                if sol is not None:
                    sol[x]=c
                    return sol
            for y in ns:options[y].add(c)
        options[x]=opts
        return None
    s=solve()
    if s is None:return
    s.update(idx)
    s[0]=-1
    return extend(H,s,11)
for level in (2,3):
    P=triangulation(level)
    for it in range(800):
        p=permute(P)
        if p is None:continue
        f,H,a,b=p
        C=lock(H,a,b)
        if not C:continue
        good=extend(H,{},10)
        if good:
            print('found',level,it,len(f),a,b,max(good.values())+1)
            json.dump(dict(level=level,permutation=f,rings=[a,b],locked=[C[x] for x in range(len(f))],free=[good[x] for x in range(len(f))]),open('example.json','w'),indent=1)
            quit()
