"""Colour-aware occupancy relaxation for odd cycles in fixed old drawings."""
import argparse,collections,functools,gzip,itertools,json,time
from pathlib import Path

def mask(X):
    q=0
    for t in X:q|=1<<t
    return q
def patterns(k):
    V=set()
    for q in itertools.product((0,1),repeat=k):
        if q in V:continue
        for z in (q,q[::-1]):
            for j in range(k):V.add(z[j:]+z[:j])
        yield q
@functools.lru_cache(None)
def incidence(word):
    r=len(word);Q=[]
    for j in (0,1):
        A=[set() for _ in word]
        for e in range(r):
            if word[e]!=j:continue
            u,v=e,(e+1)%r;A[u].add(v);A[v].add(u)
        G={};slots=0
        for a in range(r):
            if a in G:continue
            H=[a];G[a]=slots
            for u in H:
                for v in sorted(A[u]):
                    if v not in G:G[v]=slots;H.append(v)
            slots+=1
        Q.append((slots,G))
    a,b=Q[0][0],Q[1][0]
    J=[set() for _ in range(a+b)]
    for u in range(r):
        x,y=Q[0][1][u],a+Q[1][1][u]
        J[x].add(y);J[y].add(x)
    return a,b,tuple(tuple(sorted(v)) for v in J)
def tables(faces,c):
    R=[]
    for V in faces:
        D=collections.defaultdict(list)
        for f in V:D[mask(c[u] for u in f)].append(len(f)-3)
        R.append({m:tuple(sorted(T,reverse=True)) for m,T in D.items()})
    return R
def ceiling(W,a,b,C):
    return sum(sum(sorted((h for A,L in W[j].items() if A&C==A for h in L),reverse=True)[:u])
               for j,u in enumerate((a,b)))
def test(W,C,a,b,J,H,T,stat):
    D=[{m:q for m,q in Q.items() if m&C==m} for Q in W]
    N=a+b;t=(0,)*N
    L=[]
    for i in range(N):
        p=int(i>=a);G=[]
        for m in D[p]:
            if any((m|s)==C for s in D[1-p]):G.append(m)
        if not G:return False
        L.append(tuple(sorted(G,key=lambda m:(-D[p][m][0],m))))
    cnt=[collections.Counter(),collections.Counter()]
    def revise(U,domains):
        # Apply exact binary mask-compatibility until a fixed point.
        todo=[(i,j) for i in sorted(U) for j in J[i] if j in U]
        M=list(domains)
        for i,j in todo:
            B=tuple(x for x in M[i] if any((x|y)==C for y in M[j]))
            if not B:return None
            if B!=M[i]:
                M[i]=B
                todo.extend((k,i) for k in J[i] if k!=j and k in U)
        return M
    def go(U,dom,score):
        if score>=H and not U:return True
        if not U:return False
        stat['csp-prefixes']+=1
        if stat['csp-prefixes']%1024==0 and time.monotonic()>T:raise TimeoutError
        D0=revise(U,dom)
        if D0 is None:return False
        ub=score
        for j in (0,1):
            I=[i for i in U if int(i>=a)==j]
            M={u for i in I for u in D0[i]}
            extra=[g for m in M for g in D[j][m][cnt[j][m]:]]
            ub+=sum(sorted(extra,reverse=True)[:len(I)])
        if ub<H:return False
        i=min(U,key=lambda i:(len(D0[i]),-len(J[i]),i));j=int(i>=a)
        B=set(U);B.remove(i)
        for c in D0[i]:
            k=cnt[j][c];gain=D[j][c][k] if k<len(D[j][c]) else 0
            V=D0.copy()
            for h in J[i]:
                if h in B:V[h]=tuple(m for m in V[h] if (c|m)==C)
            if any(not V[h] for h in J[i] if h in B):continue
            cnt[j][c]+=1
            if go(B,V,score+gain):
                cnt[j][c]-=1;return True
            cnt[j][c]-=1
        return False
    return go(set(range(N)),L,0)
def main():
    p=argparse.ArgumentParser()
    p.add_argument('atlas');p.add_argument('palette');p.add_argument('--out',type=Path,required=True)
    p.add_argument('--lengths',type=int,nargs='+',default=[3,5,7]);p.add_argument('--seconds',type=float,default=168)
    a=p.parse_args();z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()));c=json.loads(Path(a.palette).read_text())['entries'][0]['palette']
    T=time.monotonic()+a.seconds;P={r:list(patterns(r)) for r in a.lengths};C=[mask(x) for x in itertools.combinations(range(9),7)]
    a.out.mkdir(parents=True,exist_ok=True);Q=[];K=collections.Counter();allnodes=collections.Counter()
    def save():
        (a.out/'status.json').write_text(json.dumps(dict(rows=Q,counts=dict(K),nodes=dict(allnodes)),separators=(',',':'))+'\n')
    for row in z['rotations']:
        if time.monotonic()>T-.3:break
        F=row['faces'];W=tables(F,c);rid=row['id']
        assert all((m|p).bit_count()<=7 for m,p in itertools.product(*[set(D) for D in W]))
        stat=collections.Counter();R=[]
        for r in a.lengths:
            for word in P[r]:
                if time.monotonic()>T-.25:break
                a0,b,J=incidence(word);H=2*r+(r-3 if len(set(word))==1 else 0)
                K0=[x for x in C if ceiling(W,a0,b,x)>=H]
                if not K0:
                    R.append((r,word,'colour-budget'));K[f'{r}-colour-budget']+=1
                    continue
                try:p0=next((x for x in K0 if test(W,x,a0,b,J,H,T-.1,stat)),None)
                except TimeoutError:
                    R.append((r,word,'timed'));K[f'{r}-timed']+=1
                    break
                if p0 is not None:R.append((r,word,'compatible',p0));K[f'{r}-compatible']+=1
                else:R.append((r,word,'domain-closed'));K[f'{r}-domain-closed']+=1
        allnodes.update(stat);Q.append(dict(id=rid,patterns=R))
        if len(Q)%10==0:save();print(len(Q),dict(K),dict(allnodes),flush=True)
    save();print('final',len(Q),dict(K),dict(allnodes),flush=True)
if __name__=='__main__':main()
