"""Replay the degree-ten native junction and all twenty strict cases."""
from itertools import combinations,product
import json
from pathlib import Path

def faces(n,P,R):
    assert len(R)==n and all(len(row)==len(set(row)) for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    todo=set(range(n))
    while todo:
        q=[min(todo)];todo.remove(q[0])
        for u in q:
            for v in R[u]:
                if v in todo:todo.remove(v);q.append(v)
        if len(q)==1:continue
        F={(u,v) for u in q for v in R[u]};m=len(F)//2;k=0
        while F:
            x,y=start=min(F);k+=1
            while (x,y) in F:
                F.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
            assert (x,y)==start
        assert len(q)-m+k==2

def check(d):
    E=set(map(tuple,d['edges']));n=d['n'];w=d['word9']
    P=[set(map(tuple,p))for p in d['pages']]
    assert d['status']=='CONTROL' and len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
    assert len(P)==len(d['rot'])==2 and P[0]|P[1]==E and not P[0]&P[1]
    for p,r in zip(P,d['rot']):faces(n,p,r)
    assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    return E,P

def fibres(E,w):
    assert len(w)==31 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E if v<31)
    L=[set(range(9))-{w[u]for u in range(31)if (u,v)in E}for v in range(31,35)]
    T=[(u-31,v-31)for u,v in E if u>=31]
    return sum(all(z[u]!=z[v]for u,v in T)for z in product(*L))

def main():
    d=json.loads(Path(__file__).with_name('native-pivot.json').read_text())
    D,Q=check(d['base']);E,P=check(d)
    U,V=map(set,d['sets'])
    assert len(D)==188 and len(E)==206 and d['n']==37 and d['base']['n']==35
    assert list(map(len,P))==[104,102] and all(q<=p for q,p in zip(Q,P))
    assert len(U)==9 and len(V)==8 and min(U|V)>=0 and max(U|V)<31
    assert E==D|{(u,35)for u in U}|{(v,36)for v in V}|{(35,36)}
    N=[set()for _ in range(37)]
    for a,b in E:N[a].add(b);N[b].add(a)
    def clique(S,k):
        while len(S)>=k:
            a=min(S);S.remove(a)
            if k==1 or clique(S&N[a],k-1):return True
        return False
    assert not clique(set(range(37)),8)
    modes=d['comparison_modes'];assert len(modes)==20
    seen=set()
    for item in modes:
        w=item['board'];ab=tuple(item['repeated_pair'])
        assert {w[u]for u in U}=={w[v]for v in V}==set(range(8))
        assert [e for e in combinations(sorted(U),2)if w[e[0]]==w[e[1]]]==[ab]
        assert ab not in seen
        seen.add(ab)
        assert fibres(D,w)==item['extension_count']>0
        # Each old extension has one independent choice on each reader;
        # the two choices are the same hue, so the comparison excludes them.
        L0=set(range(9))-{w[u]for u in U};L1=set(range(9))-{w[u]for u in V}
        assert L0==L1=={8} and not any(a!=b for a,b in product(L0,L1))
    assert sum(x['extension_count']for x in modes)==353
    assert fibres(D,d['blocked'])==50
    print('verified 37/206, 104+102; 20 distinct repeated pairs and 353 old extensions cut; proper nine-word')
if __name__=='__main__':main()
