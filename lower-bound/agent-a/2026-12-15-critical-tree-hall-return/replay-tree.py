"""Arguments: #1414 lean-mixed.json and #1406 replay-four-folds.py."""
import itertools,json,runpy,sys
from pathlib import Path
from tree_contact_gate import screen
b=json.loads(Path(sys.argv[1]).read_text());lib=runpy.run_path(sys.argv[2])
d=json.loads(Path(__file__).with_name('cross-path.json').read_text())
g=d['half'];E,P=lib['check'](b);A,Q=lib['check'](dict(g,status='CONTROL'));F,S=lib['check'](d)
n=b['n'];u,v=g['tall'],g['short'];x=d['v'];H=d['anchors'];M={int(i):j for i,j in d['mp'].items()}
e=lambda a,b:tuple(sorted((a,b)))
assert (n,len(E),len(A),d['n'],len(F))==(37,185,201,77,403)
assert {x}==set(range(n+2))&set(M.values()) and M[x]==x
assert A==E|{e(i,u)for i in H+[x]}|{e(i,v)for i in H}|{e(u,v)}
B=tuple(d['bridge']);assert B==e(v,M[v])
assert F==A|{e(M[i],M[j])for i,j in A}|{B}
assert S==[p|{e(M[i],M[j])for i,j in p}|({B}if j==0 else set())for j,p in enumerate(Q)]
assert list(map(len,S))==[195,208] and not lib['clique8'](77,F)
assert all(p<=q for p,q in zip(P,Q))
w=d['blocked'];assert all(w[i]!=w[j]for i,j in E) and len({w[i]for i in H+[x]})==8
W={i:w[i]for i in range(n)}|{M[i]:w[i]for i in range(n)};assert len(W)==73
U=[u,v,M[v],M[u]]
L=[set(range(9))-{W[i]for i in W if e(i,t)in F}for t in U]
T={e(a,b)for a,b in zip(U,U[1:])};assert len(T)==3
assert L[0]==L[3] and L[1]==L[2] and L[0]|{w[x]}==L[1] and len(L[0])==1
def count(T):
 return sum(all(C[U.index(a)]!=C[U.index(b)]for a,b in T)for C in itertools.product(*L))
assert count(T)==0 and all(count(T-{e})==1 for e in T)

# Unit checks for the purely structural colour screen.
# The source donor is irrelevant here: the routine's theorem assumes its criticality.
H0=range(8);F0={(u,8)for u in H0}|{(u,9)for u in H0}|{(8,9)}
assert screen(dict(n=10,edges=sorted(F0),donor=list(H0)))['result']=='NO_CERTIFICATE'
F0.remove((7,9));F0.add((0,9)) # A low-degree receiver now leaves slack.
assert screen(dict(n=10,edges=sorted(F0),donor=list(H0)))['via']=='slack_at_tree_vertex'
F1={(u,9)for u in range(8)}|{(u,10)for u in range(1,9)}|{(9,10)}
p=screen(dict(n=11,edges=sorted(F1),donor=list(range(9))))
assert p['via']=='singleton_hue_without_perfect_matching' and p['missed']==[10]
F2={tuple(sorted((u,v)))for u in range(7)for v in (9,10,11)}|{(7,9),(8,11),(9,10),(10,11)}
r=screen(dict(n=12,edges=sorted(F2),donor=list(range(9))))
assert r['via']=='independent_pair_hue_without_perfect_matching' and r['missed']==[10]
from degree_contact_gate import screen as degree_screen
assert degree_screen(dict(n=12,edges=sorted(F2),donor=list(range(9))))['via']=='monochromatic_independent_pair'
G0={(u,8)for u in range(8)}|{(u,9)for u in range(8)}|{(8,9)}|set(itertools.combinations(range(8),2))
assert degree_screen(dict(n=10,edges=sorted(G0),donor=list(range(8))))['result']=='HAS_K9'
print('77/403 [195+208], native strict Hall path; fixed mode has 0 extensions, 1 after each edge cut.')
