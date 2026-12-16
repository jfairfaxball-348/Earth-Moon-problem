"""Check certified rank-nine donor, native fold, and genuinely joint comparison."""
import argparse,json
from itertools import combinations,product
from pathlib import Path
R=Path(__file__).resolve().parent
def load(path):return json.loads(path.read_text())
def E(rows):return set(map(tuple,rows))
def key(u,v):return tuple(sorted((u,v)))
def geometry(d):
 n=d['n'];edges=E(d['edges']);P=list(map(E,d['pages']))
 assert not P[0]&P[1] and P[0]|P[1]==edges
 for p,R in zip(P,d['rot'],strict=True):
  assert len(R)==n
  D={(a,b)for u,v in p for a,b in ((u,v),(v,u))}
  assert {(u,v)for u,L in enumerate(R)for v in L}==D
  assert all(len(L)==len(set(L))for L in R)
  V=set(range(n))
  while V:
   comp=[min(V)];V.remove(comp[0])
   for u in comp:
    for v in R[u]:
     if v in V:comp.append(v);V.remove(v)
   if len(comp)==1:continue
   Q={(a,b)for a in comp for b in R[a]};m=len(Q)//2;faces=0
   while Q:
    a,b=z=min(Q);faces+=1
    while (a,b)in Q:
     Q.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
    assert (a,b)==z
   assert len(comp)-m+faces==2
 N=[set()for _ in range(n)]
 for a,b in edges:N[a].add(b);N[b].add(a)
 def clique(V,k):
  while len(V)>=k:
   a=min(V);V.remove(a)
   if k==1 or clique(V&N[a],k-1):return True
  return False
 assert not clique(set(range(n)),8)
 proper(d['word9'],n,edges)
 return P

def proper(w,n,E):
 assert len(w)==n and all(isinstance(c,int) and 0<=c<9 for c in w)
 assert all(w[a]!=w[b]for a,b in E)


def nine_seed(U,n):
 missing=set(combinations(range(n),2))-U
 if n==9:assert not missing;return
 assert n==11
 X={u for e in missing for u in e};assert len(X)==len(missing)==5
 assert all(sum(u in e for e in missing)==2 for u in X)

def donor():
 d=load(R/'sparse134-donor.json');U=E(d['base_edges']);X=set(range(11));nine_seed(U,11)
 assert len(d['steps'])==2
 for q in d['steps']:
  T=E(q['local_edges']);m=dict(q['new_map']);a,b=q['local_gap'];e=tuple(q['old_edge'])
  n=q['local_order'];assert sorted(m)==list(range(n)) and len(set(m.values()))==n
  assert key(a,b)not in T and e in U;nine_seed(T|{key(a,b)},n)
  x,=X&set(m.values());assert x in e and x in (m[a],m[b])
  y,=set(e)-{x};z,={m[a],m[b]}-{x}
  assert key(y,z)==tuple(q['bridge'])
  U=(U-{e})|{key(m[i],m[j])for i,j in T}|{key(y,z)};X|=set(m.values())
 assert len(U)==134 and X==set(range(29)) and U==E(d['edges'])
 proper(d['word9'],29,U)
 return U

def gate(X,old,hub):
    # If a five-free-hue pure Hall loss uses eight cross edges and no zero row/column,
    # then all eight are distinct pairs of a 2x4 or 4x2 rectangle.
    assert len(X)==8
    Y={e for e in X if e[0]==hub};Z=X-Y
    assert len(Y)==len(Z)==4
    left={u for u,v in Z};assert any(set(e)<=left for e in old)
    # In a 4x2 rectangle four edges at the hub repeat a pair. In a 2x4 rectangle
    # the hub fills its entire row, requiring all other left endpoints equal.
    return sorted(left)

def run():
    U=donor()
    a=load(R/'four-port-glue-54.json');b=load(R/'cross-wing-302.json');c=load(R/'alternate-302.json')
    E0,E1,E2=[set.union(*geometry(q))for q in (a,b,c)]
    M=a['second_map'];H=set(a['ports']);assert len(M)==29 and len(set(M))==29
    assert set(range(29))&set(M)==H and all(M[u]==u for u in H)
    assert U|{key(M[u],M[v])for u,v in U}<=E0
    assert E0<=E1 and E0<=E2
    assert E1-E2=={(25,51)} and E2-E1=={(12,40)}
    assert list(map(len,b['pages']))==list(map(len,c['pages']))==[151,151]
    for D,x in ((E1,b),(E2,c)):
        assert len(D)==302 and set(x.get('ports',a['ports']))==H
        assert all(u in set(range(29))-H and v in set(M)-H for u,v in D-E0)
        print('Eight-edge hub gate:',gate(D-E0,E0,22))
        for w,t in zip(x['patterns9'],((0,1,2,0),(0,1,2,2),(0,1,2,3)),strict=True):
            proper(w,54,D);assert tuple(w[v]for v in a['ports'])==t
    for (u,v),w in c['opposite']:
        e=(u,v);assert e in E1^E2
        source=E1 if e in E2 else E2
        proper(w,54,source)
        assert [w[z]for z in a['ports']]==[0,1,2,3] and w[u]==w[v]==0
    assert {tuple(e)for e,w in c['opposite']}==E1^E2
    print('Verified complementary fixed-port cuts on two 54/302 charts, both K8-free.')
if __name__=='__main__':run()
