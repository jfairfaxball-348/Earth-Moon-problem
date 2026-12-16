"""Replay the modular b-fold chromatic spectrum on the pinned 47-vertex target."""
import json
from pathlib import Path
from itertools import combinations,product
R=Path(__file__).resolve().parent
def edge(a,b):return tuple(sorted((a,b)))
def read(p):return json.loads((R/p).read_text())
groups=((0,1,5),(2,3,4))
def structure(d):
    E=set(map(tuple,d['edges']))
    assert d['n']==47 and len(E)==len(d['edges'])==261
    A=d['anchors'];O=d['outputs']
    assert A==[[0,1,2]if i in groups[0]else[3,4,2]for i in range(6)]
    assert len(set(u for m in d['modules'] for u in m))==42
    assert set(u for m in d['modules'] for u in m)==set(range(5,47))
    F=set()
    for a,o,m in zip(A,O,d['modules'],strict=True):
        assert len(a)==len(o)==3 and len(m)==7 and o==m[:3]
        F|=set(combinations(sorted(a+m),2))-{edge(u,v)for u,v in zip(a,o)}
    for g in groups:
        F|={edge(O[i][t],O[j][t])for i,j in combinations(g,2)for t in (0,1)}
    F|={edge(O[i][2],O[j][2])for i,j in product(*groups)}
    assert F==E
    return E
def proper(d,b,a,W):
    assert len(W)==47
    assert all(len(row)==len(set(row))==b and all(0<=c<a for c in row)for row in W)
    assert all(not(set(W[u])&set(W[v]))for u,v in d['edges'])
def canonical(d,b):
    assert b in (2,3,6)
    a={2:18,3:27,6:53}[b]
    A=d['anchors'];O=d['outputs'];W=[[]for _ in range(47)]
    for g in groups:
        for t,v in enumerate(A[g[0]]):W[v]=list(range(t*b,(t+1)*b))
    for n,g in enumerate(groups):
        point=3*b
        for j,i in enumerate(g):
            for t in (0,1):
                if b==2:
                    h=[0]if (j,t)==(0,0)else[1]if (j,t)==(1,0)else[2]if (j,t)==(2,1)else[]
                else:
                    h=list(range(t*b+j*(b//3),t*b+(j+1)*(b//3)))
                k=b-len(h);W[O[i][t]]=h+list(range(point,point+k));point+=k
        assert point=={2:15,3:21,6:42}[b]
        h=W[2][:b//2]if n==0 else W[2][b//2:]
        start=point+(0 if n==0 else b-b//2)
        for i in g:W[O[i][2]]=h+list(range(start,start+b-len(h)))
    for i,m in enumerate(d['modules']):
        occupied={c for v in A[i]+O[i]for c in W[v]}
        free=sorted(set(range(a))-occupied)
        for j,v in enumerate(sorted(set(m)-set(O[i]))):W[v]=free[j*b:(j+1)*b]
    proper(d,b,a,W);return W
def alpha_weight(E):
    n=47;w=[2,2,3,2,2]+[1]*42
    adj=[sum(1<<v for v in range(n)if edge(u,v)in E) for u in range(n)]
    def go(S,t):
        best=t
        while S:
            v=S&-S;S^=v;i=v.bit_length()-1
            best=max(best,go(S&~adj[i],t+w[i]))
        return best
    return go((1<<n)-1,0)
def palette(d,b,cert):
    q,r=divmod(b,6)
    fold=[6]*q+{0:[],1:[1],2:[2],3:[3],4:[2,2],5:[2,3]}[r]
    W=[[]for _ in range(47)];a=0
    for k in fold:
        X=[[c]for c in d['word10']]if k==1 else cert[str(k)]
        for i,cs in enumerate(X):W[i].extend(a+c for c in cs)
        a+={1:10,2:18,3:27,6:53}[k]
    assert a==10*b-(2*b)//3-b//2
    proper(d,b,a,W);return a,W
if __name__=='__main__':
    import sys
    d=read('target.json');E=structure(d)
    assert alpha_weight(E)==6
    C={str(b):canonical(d,b)for b in (2,3,6)}
    if '--emit' in sys.argv:(R/'colourings.json').write_text(json.dumps(C,separators=(',',':'))+'\n')
    else:assert C==read('colourings.json')
    for b in range(1,43):palette(d,b,C)
    print('Checked 261 edges, maximum independent weight 6, and explicit 18:2, 27:3 and 53:6.')
    print('Minimum for b=1..18:',[palette(d,b,C)[0]for b in range(1,19)])
