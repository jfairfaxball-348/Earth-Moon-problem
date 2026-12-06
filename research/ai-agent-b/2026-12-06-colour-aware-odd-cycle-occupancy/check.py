"""Independent finite verification by explicit physical face membership."""
import argparse,collections,gzip,itertools,json
from pathlib import Path

def canon(v):
    v=tuple(v)
    return min(z[i:]+z[:i] for z in (v,v[::-1]) for i in range(len(v)))

def representatives(r):
    return sorted({canon(v) for v in itertools.product((0,1),repeat=r)})

def search(W,faces,colour,target):
    r=len(W);lab=[]
    for page in range(2):
        blocks=[{x} for x in range(r)]
        for u,j in enumerate(W):
            if j!=page:continue
            a,b=[next(X for X in blocks if x in X) for x in (u,(u+1)%r)]
            if a!=b:blocks.remove(a);blocks.remove(b);blocks.append(a|b)
        lab.append(blocks)
    blocks=[(j,X) for j in range(2) for X in lab[j]]
    adj=[frozenset(k for k,(q,Y) in enumerate(blocks) if j!=q and X&Y) for j,X in blocks]
    P=[]
    for F in faces:
        L=[]
        for f in F:
            A=frozenset(colour[u] for u in f)
            if A<=target:L.append((A,len(f)-3))
        P.append(L)
    threshold=2*r+(r-3 if len(set(W))==1 else 0)
    if sum(sum(sorted((d for _,d in P[j]),reverse=True)[:len(x)]) for j,x in enumerate(lab))<threshold:
        return None
    # Choose a face directly. For fixed colour sets on labels, any number
    # of blocks may share one face, and each physical face counts once.
    # Distinct choices with the same colours can use highest weights first:
    # swapping face identities within a colour class preserves every
    # compatibility constraint. Already-used choices of the same class
    # are dominated by choosing the next unused face of that class.
    D=[]
    for F in P:
        K=collections.defaultdict(list)
        for A,h in F:K[A].append(h)
        D.append({A:sorted(V,reverse=True) for A,V in K.items()})
    U={i:set(D[j]) for i,(j,_) in enumerate(blocks)}
    def dfs(U,seen,score):
        if not U:return score>=threshold
        bound=score
        for j in range(2):
            keys=set().union(*(F for i,F in U.items() if blocks[i][0]==j))
            gains=sorted((x for A in keys for x in D[j][A][seen[j,A]:]),reverse=True)
            bound+=sum(gains[:sum(blocks[i][0]==j for i in U)])
        if bound<threshold:return False
        i=min(U,key=lambda i:(len(U[i]),-len(adj[i]),i));j=blocks[i][0]
        for A in U[i]:
            V={k:({B for B in F if A|B==target} if k in adj[i] else F) for k,F in U.items() if k!=i}
            if not all(V.values()):continue
            X=D[j][A];h=seen[j,A];nn=seen.copy();nn[j,A]+=1
            if dfs(V,nn,score+(X[h] if h<len(X) else 0)):return True
        return False
    return dfs(U,collections.Counter(),0)

def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','status'):p.add_argument(k)
    a=p.parse_args()
    z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()))
    c=json.loads(Path(a.palette).read_text())['entries'][0]['palette']
    S=json.loads(gzip.decompress(Path(a.status).read_bytes()))['rows']
    assert len(S)==len(z['rotations'])==163 and set(c)==set(range(9)) and len(c)==38
    assert all(c[u]!=c[v] for j in (1,2) for u,v in z['root'][f'edges_part{j}'])
    targets=tuple(map(frozenset,itertools.combinations(range(9),7)))
    counts=collections.Counter();remain=collections.defaultdict(list)
    best={r:representatives(r) for r in (3,5,7)}
    for D,R in zip(z['rotations'],S,strict=True):
        assert D['id']==R['id']
        F=D['faces']
        for f,g in itertools.product(*F):assert len({c[u] for u in f+g})<=7
        X={(r,canon(w)):s for r,w,s,*x in R['patterns']}
        assert len(X)==len(R['patterns'])==sum(map(len,best.values()))
        for r,W in best.items():
            for w in W:
                result=[search(w,F,c,q) for q in targets]
                s='compatible' if any(result) else ('domain-closed' if False in result else 'colour-budget')
                assert X[r,w]==s,(r,w,D['id'],s,X[r,w])
                counts[r,s]+=1
                if s=='compatible':remain[r].append((D['id'],w))
    print(sorted(counts.items()))
    print('Remaining C5:',remain[5])
    assert not remain[7] and len(remain[5])==12 and len(remain[3])==530
if __name__=='__main__':main()
