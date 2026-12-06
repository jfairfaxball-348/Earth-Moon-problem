"""Literal connected spherical rotation and colour checks, standard library only."""
from pathlib import Path
import itertools,json

def ed(u,v):return tuple(sorted((u,v)))
def page(n,E,R):
    D=[set() for _ in range(n)]
    for u,v in E:D[u].add(v);D[v].add(u)
    assert len(R)==n
    for u in range(n):assert len(R[u])==len(D[u]) and set(R[u])==D[u]
    S={0}
    for _ in range(n):S|={v for u in list(S) for v in D[u]}
    assert len(S)==n
    T={(u,v) for u in range(n) for v in D[u]};count=0;length=[]
    while T:
        a=min(T);x=a;k=0
        while x in T:
            T.remove(x);u,v=x;w=R[v][(R[v].index(u)+1)%len(R[v])]
            x=(v,w);k+=1
        assert x==a
        count+=1;length.append(k)
    assert n-len(E)+count==2
    return sorted(length)

def main():
    q=json.loads(Path(__file__).with_name('control.json').read_text());n=q['n'];assert n==12 and q['removed']==[0,10]
    P=[{tuple(e) for e in q[f'edges_part{j}']} for j in (1,2)]
    assert [len(S) for S in P]==[30,29] and not P[0]&P[1]
    L=[page(n,E,R) for E,R in zip(P,q['rotations'])]
    assert L==[[3]*20,[3]*18+[4]]
    E=P[0]|P[1]
    A={(u,v) for u,v in itertools.combinations(range(12),2)
       if (u<5<=v) or (v<5 and v-u in (1,4)) or (u>=5 and (u,v)!=(10,11))}
    assert E==A-{(0,10)}
    c=q['colouring9'];assert len(c)==n and set(c)==set(range(9)) and all(c[u]!=c[v] for u,v in E)
    print('Spherical pages of 30 and 29 edges; literal proper nine-colouring; no-eight follows from the cycle-bank argument.')
if __name__=='__main__':main()
