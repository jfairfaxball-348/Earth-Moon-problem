"""Check native split-rank-seven squares. Python standard library only."""
from itertools import combinations,product
from pathlib import Path
import json

def e(u,v):
    return tuple(sorted((u,v)))

def plane(n,page,rotation):
    assert len(rotation)==n
    assert all(len(x)==len(set(x))for x in rotation)
    darts={(v,u)for v,ns in enumerate(rotation)for u in ns}
    assert len(darts)==2*len(page) and darts=={d for u,v in page for d in ((u,v),(v,u))}
    todo=set(range(n))
    while todo:
        seed=min(todo);W={seed};stack=[seed]
        while stack:
            for v in rotation[stack.pop()]:
                if v not in W:W.add(v);stack.append(v)
        todo-=W
        if len(W)==1:continue
        L={(u,v)for u,v in darts if u in W}
        m=len(L)//2;f=0
        while L:
            start=min(L);u,v=start
            while True:
                L.remove((u,v));q=rotation[v]
                u,v=v,q[(q.index(u)-1)%len(q)]
                if (u,v)==start:break
            f+=1
        assert len(W)-m+f==2

def clique_pentagon(J,E,rank):
    assert len(J)==rank+5
    Q={u for u in J if all(e(u,v)in E for v in J-{u})}
    assert len(Q)==rank
    C=J-Q;N={u:{v for v in C-{u}if e(u,v)in E}for u in C}
    assert all(len(S)==2 for S in N.values())
    # A simple 2-regular graph on five vertices must be the 5-cycle.
    return rank+3


def K(Q):return set(combinations(sorted(Q),2))
def edges(Q):return set(map(tuple,Q))
def graph(q):
    n=q['n'];P=[edges(p)for p in q['pages']]
    assert not P[0]&P[1]
    assert all(0<=u<v<n for F in P for u,v in F)
    for p,Z in zip(P,q['rot']):plane(n,p,Z)
    return set.union(*P)
def word(n,F,w):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in F)
def clamp_path(F,C,role):
    u,v,w,a,b=role
    L=K(C)|{e(u,i)for i in C-{a}}|{e(v,i)for i in C-{a,b}}|{e(w,i)for i in C-{b}}|{e(u,v),e(v,w)}
    assert F&K(C|{u,v,w})==L
    return L,{u,v,w},{a,b}
def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    for q in D['clamps']:
        F=graph(q);C=set(q['clique']);x=q['input'];L,P,R=clamp_path(F,C,q['roles'])
        S={j for j in C if e(x,j)in F};assert F==L|{e(x,j)for j in P|S}
        assert set(map(int,q['words']))==C-S
        for k,w in q['words'].items():
            word(12,F,w);assert all(w[i]==i for i in C) and w[x]==int(k)
    for q in D['pairs']:
        F=graph(q);C=set(q['clique']);x,y=q['guard'];L,P,R=clamp_path(F,C,q['roles'])
        S=[{j for j in C if e(z,j)in F}for z in (x,y)]
        assert F==L|{e(x,j)for j in P|S[0]}|{e(y,j)for j in P|S[1]}|({e(x,y)}if q['actual']else set())
        modes={(a,b)for a,b in product(C-S[0],C-S[1]) if {a,b}!=R and (not q['actual']or a!=b)}
        assert modes=={tuple(map(int,k.split(',')))for k in q['modes']}
        for k,w in q['modes'].items():
            word(13,F,w);assert all(w[i]==i for i in C) and (w[x],w[y])==tuple(map(int,k.split(',')))
    for q in D['loans']:
        F=graph(q);C=set(q['clique']);x=q['input'];u,v=q['outputs'];a,b=q['borrow']
        assert K(C)<=F and a!=b and a in C and b in C
        assert {i for i in C if e(u,i)in F}==C-{a}
        assert {i for i in C if e(v,i)in F}==C-{b}
        assert {e(x,u),e(x,v)}<=F
        w=q['activation_word'];word(11,F,w);assert w[x]not in {w[i]for i in C}
        assert w[u]==w[a] and w[v]==w[b]
        # In eight colours the old clique already fills the palette:
        # assign each output its omitted hue and x the unused reference site.
        p=next(i for i in q['refs'] if e(x,i)not in F)
        d={i:j for j,i in enumerate(sorted(C))}|{u:sorted(C).index(a),v:sorted(C).index(b),x:sorted(C).index(p)}
        assert all(d[i]!=d[j]for i,j in F)
    for q in D['resolved']:
        E=graph(q);F=edges(q['parent_edges']);v=q['output'];p,r=q['guard']
        a,b=q['compared'],q['copy'];assert E==F|{e(v,a)}
        Q=set(range(2,7));T={0,8,9,12};assert K(Q)<=F and a!=b
        S={i for i in range(13)if e(i,v)in F};assert (Q|T)-S=={a,b} and S<=Q|T
        assert all(e(12,i)in F for i in Q|{0,8,9}) and {e(0,9),e(8,9)}<=F
        assert all(e(i,j)in F for i,j in product(Q,{0,8,9}))
        assert len(E)==72
        w=q['word9'];word(14,E,w);assert w[p]!=w[r] and w[v]==w[b]
        if q['equal_guard_word9'] is not None:
            w=q['equal_guard_word9'];word(14,E,w);assert w[p]==w[r]
    q=D['two_spare'];F=graph(q);C=set(q['clique']);U=set(q['inputs'])
    L,P,R=clamp_path(F,C,q['path_roles'])
    assert len(C)==7 and len(U)==4 and F==L|{e(x,y)for x,y in product(U,P)}
    assert len(F)==52
    w=q['word8'];word(14,F,w);assert len(set(w))==8
    D0={u:i for i,u in enumerate(q['clique'])}
    A={D0[u]for u in R}
    for k,w in q['examples'].items():
        z=list(map(int,k.split(',')));S=set(z)
        expected=not {7,8}<=S and not(A<=S and bool(S&{7,8}))
        assert expected==(w is not None)
        if w is not None:
            word(14,F,w);assert all(w[u]==i for u,i in D0.items())
            assert [w[u]for u in q['inputs']]==z
    print('Verified shared-path clamps, six crossed bank loans and six resolved Moser copies.')
if __name__=='__main__':main()
