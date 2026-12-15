"""Inputs: reader triangle, compact reader core, original reader chart, then augments."""
from pathlib import Path
import json,sys
from itertools import product

f,b,a,*aug=(json.loads(Path(p).read_text())for p in sys.argv[1:])
M=f['maps'];n=f['n'];x=b['reader'];p=b['guards'][0];S=b['source_labels']
E={tuple(e)for e in f['edges']}
L={(tuple(q['pattern']),q['receiver']):[q['word'][u]for u in S]for q in a['pattern_lifts']}
T=sorted({k[0]for k in L});assert len(T)==10 and sum(len(set(t))==4 for t in T)==5
def extend(g,w):
    n1=g['n']
    old=[set() for _ in range(n1-n)]
    links=[set() for _ in old]
    edges=set(map(tuple,g['edges']))
    assert {q for q in edges if q[1]<n}==E
    for u,v in edges-E:
        if u<n:old[v-n].add(u)
        else:links[v-n].add(u-n)
    A=[sorted(set(range(9))-{w[u]for u in s})for s in old]
    for z in product(*A):
        if all(z[j]!=z[i]for j,A in enumerate(links) for i in A):
            q=w+list(z);assert all(q[u]!=q[v]for u,v in edges);return q
def word(patterns):
    large=[i for i,t in enumerate(patterns)if len(set(t))==4]
    zero=large[0] if large else 0
    targets=iter([1,2])
    w=[None]*n
    for i,t in enumerate(patterns):
        h=0 if i==zero else next(targets)
        src=L[t,0 if h==0 else 8]
        table={0:0} if h==0 else {8:0,0:h}
        rem=list(sorted(set(range(9))-set(table.values())))
        table.update(zip(sorted(set(range(9))-set(table)),rem))
        for j,v in enumerate(src):
            u=M[i][j];k=table[v]
            assert w[u] is None or w[u]==k
            w[u]=k
    assert all(w[u]!=w[v]for u,v in E)
    return w
cnt=0
for pat in product(T,repeat=3):
    if sum(len(set(t))==4 for t in pat)>1:continue
    w=word(pat)
    for g in aug:
        q=extend(g,w)
        assert q is not None,pat
        # Verify projected mode on this exact graph's cycle labels.
        for j,m in enumerate(M):
            norm={}
            assert tuple(norm.setdefault(q[m[v]],len(norm))for v in b['ports'])==pat[j]
    cnt+=1
assert cnt==500
print("The same 500 canonical old words lift in every tested augmented graph.")
