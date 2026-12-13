"""Replay the symmetric terminal and its exact per-page obstruction certificates."""
from pathlib import Path
import itertools as I,json
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('terminal.json').read_text());S=D['strip'];Q=verify_pages(S);F=Q[0]|Q[1]
def K(V):return set(I.combinations(sorted(V),2))
def J(U,V):return {edge(a,b)for a,b in I.product(U,V)}
A,B=S['terminals'];assert (A,B)==(8,9)
U={1,2,3,4};V=set(range(8))-U
assert F==K(range(8))|J([A],U)|J([B],V) and not any(0 in e or B in e for e in Q[0])
assert (0,1)in Q[1]
d=D['target'];P=d['local_verified'];M={int(v):u for v,u in P['mapping'].items()}
sc=P['source'];Q=verify_pages(sc)
assert M[11]==22 and M[12]==23 and M[sc['apex']]==38
W=[{edge(M[a],M[b])for a,b in E}for E in Q]
assert W==[set(map(tuple,q))for q in P['edge_pages']]
assert not W[0]&W[1] and len(W[0])==len(W[1])==31
X=set(M.values());T=set(map(tuple,d['edges']))
assert T&K(X)==W[0]|W[1] and len(T)==228 and len(d['word10'])==41
assert all(d['word10'][a]!=d['word10'][b]for a,b in T)

def kuratowski(L):
    # Suppress degree-two subdivision vertices until K5 or K3,3 remains.
    while True:
        V={v for e in L for v in e}
        S={v:{w for p in L for w in p if v in p and v!=w}for v in V}
        x=next((u for u in V if len(S[u])==2),None)
        if x is None:break
        u,v=sorted(S[x]);e=edge(u,v)
        assert e not in L
        L=(L-{edge(x,u),edge(x,v)})|{e}
    if len(V)==5:assert L==K(V)
    else:
        assert len(V)==6
        U=S[min(V)]
        assert len(U)==3 and L==J(U,V-U)

for Q,checks in zip(W,D['obstructions'],strict=True):
    for z in checks:
        a,b=z['added'];e=edge(a,b);F=set(map(tuple,z['witness']))
        assert e not in Q and e in F and F<=Q|{e}
        kuratowski(F)
assert (23,38)in W[0] and (22,38)in W[1]
old=set(range(30))|{38};sep={8,15,38}
F=T&K(old);U=set(range(22))-{8,15};V=set(range(22,30))
assert len(old)==31 and len(F)==168 and (8,15)not in F
assert not F&J(U,V)
# A prefix component returning from a to b or x on page 0, or from b
# to a or x on page 1, is impossible (take the first boundary hit).
# Equality in the disconnected Euler bound forces one isolate and
# a triangulation on the remaining sites, contradicting the cut S.
print('native 4+4 split strip',len(set.union(*verify_pages(S))))
print('native 13/62 symmetric end cell; four exact fixed-page forbidden return chords')
