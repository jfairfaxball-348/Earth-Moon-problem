from pathlib import Path
from collections import Counter
from itertools import combinations
import json
from rotation import rotation, e

D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def K(U):return set(combinations(sorted(U),2))
def read(X):
    P=[set(map(tuple,p))for p in X['pages']]
    assert len(P)==2 and not P[0]&P[1]
    for r,p in zip(X['rot'],P,strict=True):
        assert len(r)==X['n'];rotation(r,p)
    return P
def count(X,E,ports):
    C=X['clique']; assert len(set(C))==8 and K(C)<=E
    V=range(X['n']); N=[{a if b==x else b for a,b in E if x in (a,b)}for x in V]
    w=[-1]*X['n'];H=Counter()
    for i,u in enumerate(C):w[u]=i
    order=sorted(set(V)-set(C),key=lambda u:(-len(N[u]&set(C)),-len(N[u]),u))
    def dfs(j):
        if j==len(order):
            H[sum((w[u]==w[v])<<i for i,(u,v) in enumerate(ports))]+=1
            return
        v=order[j]
        for c in set(range(9))-{w[u]for u in N[v]}:
            w[v]=c;dfs(j+1);w[v]=-1
    dfs(0)
    assert H=={int(k):v for k,v in X['counts'].items()}
    return H
def replay_words(X,E,ports,root,name,wanted):
    assert set(map(int,X['words']))==wanted
    for k,w in X['words'].items():
        assert len(w)==X['n'] and set(w)==set(range(9))
        assert all(w[u]!=w[v]for u,v in E)
        assert int(k)==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(ports))+16*(w[root]!=w[name])

A=D['parent']['parent'];A0=read(A)
# Both guard splits preserve the induced 11-vertex K6 join C5.
F=A0[0]|A0[1];missing=K(range(11))-F
rim={u for f in missing for u in f}
assert len(missing)==len(rim)==5 and all(sum(u in f for f in missing)==2 for u in rim)
U=D['parent'];XT=U['tile'];P0=read(XT)
for h,p in enumerate(A0):
    x,c=(11,13)if h==0 else (12,14)
    assert P0[h]=={e(c if u==x else u,c if v==x else v)for u,v in p}
Q=read(U); S=[set(map(tuple,p))for p in U['shell']]
assert all(p|s==q for p,s,q in zip(P0,S,Q,strict=True))
for p,s in zip(P0,S,strict=True):
    assert {u for f in p for u in f}&{u for f in s for u in f}=={2}
s=S[0]|S[1]
C=set(range(15,23))
assert s==K(C)|{e(2,u)for u in C-{15}}|{e(u,v)for u in (11,12)for v in (15,21,22)}
ports=[[2,11],[2,12],[11,13],[12,14]];assert XT['flags']==ports
H=count(XT,P0[0]|P0[1],ports);assert set(H)==set(range(16))-{12}
expect={k+16 for k in H}|{k for k in H if not k&3}
assert len(expect)==18 and U['n']==23 and sum(map(len,Q))==107
replay_words(U,Q[0]|Q[1],ports,2,15,expect)
for f,(h,rot) in zip(ports[2:],U['alias_ghosts'],strict=True):
    rotation(rot,Q[h]|{tuple(f)})
for h,rot in enumerate(U['ghost']):
    rotation(rot,Q[h]|{(2,21)})
# The inactive clone from each page can be identified without identifying
# either literal guard or the common reserve. Any duplicate has one owner.
M={int(a):b for a,b in D['map'].items()};assert M=={u:u if u<14 else u-1 for u in range(23)}
def images(P):
    return [{e(M[u],M[v])for u,v in p}for p in P]
for h,p in enumerate(P0):
    assert not any((14 if h==0 else 13) in f for f in p)
E=read(D);Y=images(Q);I=Y[0]&Y[1]
assert E[0]|E[1]==Y[0]|Y[1] and all(y-I<=p<=y for y,p in zip(Y,E,strict=True))
assert D['n']==22 and sum(map(len,E))==106
T=D['subtile'];B=read(T);Y=images(P0);I=Y[0]&Y[1]
assert B[0]|B[1]==Y[0]|Y[1] and all(y-I<=p<=y for y,p in zip(Y,B,strict=True))
ports[-1]=[12,13];assert T['flags']==ports
C0=count(T,B[0]|B[1],ports)
assert sum(C0.values())==400 and set(C0)=={0,1,2,3,5,8,9,10,15}
assert all(k&3 for k in C0 if k&4)
assert D['actual_trigger']==[11,13]
want={k+16 for k in C0}|{k for k in C0 if not k&3}
assert len(want)==11
replay_words(D,E[0]|E[1],ports,2,14,want)
assert D['rail']==[2,20]
for h,r in enumerate(D['ghost']):
    rotation(r,E[h]|{(2,20)})
print('exact-nine double guard split carry',len(expect),'exact masks')
print('exact-nine folded single trigger',len(want),'exact masks; 400 normalized tile words; actual rail open in both planes')
