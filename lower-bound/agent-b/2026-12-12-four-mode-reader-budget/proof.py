"""A reproducible colour check for the exact 22/118 four-mode A/B weld."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import edge,verify_pages
D=Path(__file__).parent
V=set(range(22));A=set(range(9));B=set(range(12,21));r,s,v,w=9,10,11,21
TA=A|{r,s};TB=B|{s,w}
K=lambda S:set(combinations(sorted(S),2))
J=lambda S,T:{edge(a,b)for a,b in product(S,T)}
raw=json.loads((D/'agent-a-export.json').read_text())
P=verify_pages(dict(n=22,pages=[sorted({edge(u,v)for u,L in enumerate(R)for v in L})for R in raw['rot']],rot=raw['rot']))
F=P[0]|P[1]
def split(T):
    old=F&K(T);H={u for u in T if sum(u in e for e in old)==8};R=T-H
    assert len(H)==4 and len(R)==5 and K(H)|J(H,R)<=old
    assert all(sum(u in e for e in old if set(e)<=R)==2 for u in R)
    return H,R,old
HA,RA,FA=split(A);HB,RB,FB=split(B)
LA={0,4};LB={12,16}
assert len(HA&LA)==len(HB&LB)==1 and (0,4)in FA and (12,16)in FB
assert F==FA|FB|K({r,s,v,w})|J(A,{r,s})|J(B,{s,w})|J(A-LA,{v})|J(B-LB,{r})
assert [len(P[0]),len(P[1])]==[59,59]
def check(F,hue):
 return len(hue)==22 and set(hue)<=set(range(9)) and all(hue[a]!=hue[b]for a,b in F)
assert all(check(F,w)for w in raw['words'].values())
def search(U,G,seed,k,ban=None):
    ban=ban or {}
    N={u:{v for v in U-{u}if edge(u,v)in G}for u in U}
    w=seed.copy()
    def go(V):
        if not V:return w.copy()
        X={u:k-{w[v]for v in N[u]if v in w}-ban.get(u,set())for u in V}
        u=min(V,key=lambda u:(len(X[u]),u))
        for c in sorted(X[u]):
            w[u]=c;q=go(V-{u})
            if q is not None:return q
        w.pop(u,None);return None
    if any(w[a]==w[b]for a,b in G if a in w and b in w):return None
    return go(U-w.keys())
def gen():
  words={}
  for M,hot,guard,marked,body,obs,holes in [(TA,v,w,(r,s),B,r,LB),(TB,r,v,(s,w),A,v,LA)]:
    E=F&K(M)
    for e in sorted(E):
      h=search(M,E-{e},{},set(range(8)))
      assert h is not None
      h[hot]=8;h[guard]=min(set(range(8))-{h[u]for u in marked})
      colors=set(range(9))-{h[u]for u in ([(s,w),(r,s)][int(M==TB)])}
      if h[obs] in colors:
        fixed={min(holes&(HB if body==B else HA)):h[obs]}
      else:
        fixed={}
      z=search(body,F&K(body),fixed,colors);assert z is not None
      h.update(z);t=[h[u]for u in sorted(V)]
      assert len(set(t[u]for u in M))<=8 and check(F-{e},t)
      words[('a'if M==TA else'b')+':'+','.join(map(str,e))]=t
  return words
def missing_pairs():
    local={}
    for U,body,cover,t,l in [(A,FA,{0,1},2,LA),(B,FB,{1,3},0,LB)]:
        L={}
        for u in sorted(U):
            a=next(z for z in sorted(l)if z!=u)
            init={u:8,a:t}
            ban={x:({8}if x!=u else set())|({t}if x!=a else set())for x in U}
            q=search(U,body,init,set(range(9))-cover,ban)
            assert q is not None
            L[u]=q
        local[min(U)]=L
    witnesses={}
    for a,b in product(sorted(A),sorted(B)):
        z={r:0,s:1,v:2,w:3,**local[0][a],**local[12][b]}
        witnesses[f'{a},{b}']=[z[u]for u in V]
    return witnesses
def distinguish(t,x,side):
    for a in raw['words'].values():
        if a[t]!=a[x]:return a
    # The compared frame site t has no contacts within side in this
    # case. Swap its colour with a name absent from the other three
    # frame sites, inside the side only.
    assert all(edge(t,u)not in F for u in side) and x in side
    a=list(next(iter(raw['words'].values())));z=a[t];c=min(set(range(9))-{a[i]for i in [r,s,v,w]})
    for u in sorted(side):
        if a[u]==z:a[u]=c
        elif a[u]==c:a[u]=z
    assert check(F,a)
    return a
if __name__=='__main__':
 import sys
 if len(sys.argv)>1:
    (D/'trade-words.json').write_text(json.dumps(gen())+'\n')
    (D/'transversal-words.json').write_text(json.dumps(dict(pairs=missing_pairs(),exceptions={str(t):{str(x):distinguish(t,x,side)for x in V-M-{s,t}}for M,t,side in [(TA,r,B),(TB,w,A)]}))+'\n')
 words=json.loads((D/'trade-words.json').read_text())
 assert len(words)==100
 for M,prefix in [(TA,'a'),(TB,'b')]:
    for e in F&K(M):
        t=words[prefix+':'+','.join(map(str,e))]
        assert check(F-{e},t) and len(set(t[u]for u in M))<=8
 print('both actual 11-site transversals have checked eight-on-the-set words after each of their 100 possible individual edge deletions')
 G=json.loads((D/'transversal-words.json').read_text())
 assert set(G['pairs'])=={f'{a},{b}'for a,b in product(A,B)}
 for a,b in product(A,B):
     z=G['pairs'][f'{a},{b}'];assert check(F,z)and {u for u in V if z[u]==8}=={a,b}
 assert set(G['exceptions'])=={str(r),str(w)}
 for M,t in [(TA,r),(TB,w)]:
     zs=G['exceptions'][str(t)]
     assert {int(x)for x in zs}==V-M
     for x,z in zs.items():assert check(F,z)and z[int(x)]!=z[t]
 print('all 81 missed-site witnesses and unique minimum 11-site support checks replay')
