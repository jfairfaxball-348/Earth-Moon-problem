from itertools import combinations, product
from pathlib import Path
import json

def edge(a,b):return tuple(sorted((a,b)))
def proper(w,E,k):return len(w)==17 and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in E)
def faces(p,R):
    todo={(u,v)for u,row in enumerate(R)for v in row}
    assert len(R)==17 and all(row and len(set(row))==len(row) for row in R)
    assert todo=={a for u,v in p for a in ((u,v),(v,u))}
    U={0};L=[0]
    for u in L:
        for v in R[u]:
            if v not in U:U.add(v);L.append(v)
    assert len(U)==17
    f=0
    while todo:
        u,v=z=min(todo);f+=1
        while (u,v) in todo:
            todo.remove((u,v));u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
        assert (u,v)==z
    assert 17-len(p)+f==2
    return f

def main():
    d=json.loads(Path(__file__).with_name('two-bridges.json').read_text())
    n=d['n']; assert n==17 and d['status']=='CONTROL'
    a=d['anchors'];B=dict(d['map'])
    assert len(B)==len(set(B.values()))==10 and set(B)==set(range(10))
    assert set(B.values())&set(range(10))==set(a) and all(B[u]==u for u in a)
    M=set(map(tuple,d['pairs']))
    assert len(M)==3 and len({u for e in M for u in e})==6
    other=[next(v for v in e if v!=u)for u in a for e in M if u in e]
    assert len(other)==3 and not set(a)&set(other)
    K=set(combinations(range(10),2))-M
    J=[edge(v,B[v])for v in other]; bridge=set(map(tuple,d['bridges']))
    assert len(bridge)==2 and bridge<=set(J) and set(map(tuple,d['missing_bridges']))==set(J)-bridge
    E=K|{edge(B[u],B[v])for u,v in K}|bridge
    assert E==set(map(tuple,d['edges'])) and len(E)==len(d['edges'])==83
    p=[set(map(tuple,q))for q in d['pages']]
    assert len(p)==len(d['rot'])==2 and not p[0]&p[1] and p[0]|p[1]==E
    assert [faces(q,r) for q,r in zip(p,d['rot'])]==[25,28] and proper(d['word9'],E,9)
    assert all(len(set(combinations(U,2))-E)>=2 for U in combinations(range(n),9))
    def lift(x,y,k):
        w={u:i for i,u in enumerate(a)}
        take=iter(range(3,k))
        for z,ports in [(x,other),(y,[B[v]for v in other])]:
            for i,v in enumerate(ports):w[v]=next(take) if z[i] else i
        for module in [set(range(10)),set(B.values())]:
            unused=iter(sorted(set(range(k))-{w[v]for v in module if v in w}))
            for v in sorted(module-w.keys()):w[v]=next(unused)
        return [w[v]for v in range(17)]
    out={}
    for k in (8,9):
        modes=[]
        for x,y in product(product((0,1),repeat=3),repeat=2):
            if 7+max(sum(x),sum(y))>k or any(not (x[i] or y[i])for i in range(3) if J[i] in bridge):continue
            # At most four unequal outputs; give them mutually distinct non-anchor hues.
            assert proper(lift(x,y,k),E,k)
            modes.append((x,y))
        out[k]=modes
    assert len(out[8])==2 and len(out[9])==21
    assert proper(d['word8'],E,8) and set(d['word8'])==set(range(8))
    print('17/83 [40+43], exact eight. Eight-word modes:',out[8],'; nine-word modes:',len(out[9]))
    assert not any(sum(x)<=1 and sum(y)<=1 and all(x[i] or y[i] for i in range(3))for x,y in product(product((0,1),repeat=3),repeat=2))
    assert proper(lift((1,1,0),(0,0,1),9),E|set(J),9)
    t=json.loads(Path(__file__).with_name('three-bridges.json').read_text())
    F=E|set(J)
    q=[set(map(tuple,row))for row in t['pages']]
    assert t['n']==17 and t['status']=='CONTROL' and t['map']==d['map']
    assert len(F)==84 and F==set(map(tuple,t['edges']))==q[0]|q[1] and not q[0]&q[1]
    assert [faces(z,R)for z,R in zip(q,t['rot'])]==[25,29] and proper(t['word9'],F,9)
    assert all(len(set(combinations(U,2))-F)>=2 for U in combinations(range(17),9))
    assert all(any(e in F for e in combinations(U,2))for U in combinations(range(17),3))
    assert min(sum(v in e for e in F)for v in range(17))==9
    print('17/84 [40+44], all three physical comparisons, exact nine, alpha=2.')

if __name__=='__main__':main()
