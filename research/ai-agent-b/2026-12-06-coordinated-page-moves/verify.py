"""Independently replay all one- and two-edge transfer decisions."""
import argparse,collections,gzip,itertools as it,json
from pathlib import Path
import networkx as nx

def G(n,E):
    h=nx.Graph();h.add_nodes_from(range(n));h.add_edges_from(E);return h
def planar(n,E):return nx.check_planarity(G(n,E))[0]

def count(h):
    n=h['n'];P=[set(map(tuple,U)) for U in h['base']]
    assert not P[0]&P[1] and all(planar(n,U) for U in P)
    assert all(0<=u<v<n for u,v in P[0]|P[1])
    B=[{},{}];S=collections.Counter()
    for j,e,W in h['blocked']:
        e=tuple(e);U=set(map(tuple,W));assert e in P[j] and e in U and U<=P[1-j]|{e}
        assert e not in B[j] and not planar(n,U)
        B[j][e]=U
    for j in (0,1):
        for e in P[j]:
            if e not in B[j]:
               assert planar(n,P[1-j]|{e})
               S['legal_single']+=1
    good=[]
    for j,k in ((0,0),(0,1),(1,1)):
      V=it.combinations(sorted(P[j]),2) if j==k else it.product(sorted(P[j]),sorted(P[k]))
      for e,f in V:
         S['all_pairs']+=1
         r=e in B[j];s=f in B[k];t=int(r)+int(s)
         if j==k:
            if r or s:continue
            ok=planar(n,P[1-j]|{e,f})
         elif not t:ok=True
         else:
            if r and f not in B[j][e]:continue
            if s and e not in B[k][f]:continue
            S['conflict_survivors']+=1
            ok=planar(n,(P[0]-{e})|{f}) and planar(n,(P[1]-{f})|{e})
         if ok:
            S[f'legal_{t}_blocked']+=1
            if t==2:good.append((e,f))
    assert good==[(tuple(a),tuple(b)) for a,b in h['both_blocked']]
    return S

def main():
    p=argparse.ArgumentParser();p.add_argument('--evidence');a=p.parse_args()
    file=Path(a.evidence) if a.evidence else Path(__file__).with_name('evidence.json.gz')
    data=json.loads(gzip.decompress(file.read_bytes()))
    C=collections.Counter()
    for h in data:
      S=count(h)
      assert [S[f'legal_{i}_blocked'] for i in range(3)]==h['expected']
      C.update(S);print(h['root'],h['n'],dict(S),flush=True)
    assert len(data)==4 and C['all_pairs']==33180
    assert [C[f'legal_{i}_blocked'] for i in range(3)]==[460,68,5]
    print('Verified all',C['all_pairs'],'pairs:',[C[f'legal_{i}_blocked'] for i in range(3)],
          'legal with zero, one, or both individually blocked.')

if __name__=='__main__':main()
