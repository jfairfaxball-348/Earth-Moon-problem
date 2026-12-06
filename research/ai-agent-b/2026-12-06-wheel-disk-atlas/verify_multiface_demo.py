"""Check the explicit two-page K8 demonstration without a planarity library."""
import itertools as it,json
from pathlib import Path
D=Path(__file__).resolve().parent

def planar_rotation(n,E,r):
    A=[set() for _ in range(n)]
    for u,v in E:
       assert 0<=u<v<n;A[u].add(v);A[v].add(u)
    W=[tuple(r[str(u)]) for u in range(n)]
    assert all(len(L)==len(set(L)) and set(L)==A[u] for u,L in enumerate(W))
    V=set(range(n));C=[]
    while V:
       u=min(V);Q=[u];S={u}
       for u in Q:
          for v in A[u]-S:S.add(v);Q.append(v)
       C.append(S);V-=S
    for S in C:
       D0={(u,v) for u in S for v in A[u]};seen=set();f=0
       for uv in sorted(D0):
          if uv in seen:continue
          q=uv;f+=1
          while q not in seen:
             seen.add(q);u,v=q;i=W[v].index(u);q=(v,W[v][(i-1)%len(W[v])])
          assert q==uv
       assert seen==D0
       if not D0:f=1
       assert len(S)-len(D0)//2+f==2

def main():
 h=json.loads((D/'K8-multiface-demo.json').read_text());n=h['n'];assert n==45
 A,B=[set(map(tuple,h['edges_part'+str(i)])) for i in (1,2)];U=A|B
 assert not A&B and len(A)==len(h['edges_part1']) and len(B)==len(h['edges_part2'])
 for E,R in zip((A,B),h['rotations']):planar_rotation(n,E,R)
 C=h['colouring9'];assert len(C)==n and all(0<=c<9 for c in C)
 assert all(C[u]!=C[v] for u,v in U)
 K=set(h['core']);assert len(K)==8 and set(it.combinations(sorted(K),2))<=U
 N=[len({v if u==z else u for u,v in U if z in (u,v)}-K) for z in K]
 assert min(N)>=2
 print('Verified 45 labelled vertices, K8 with at least two outside neighbours apiece, two sphere embeddings, proper nine-colouring.')
if __name__=='__main__':main()
