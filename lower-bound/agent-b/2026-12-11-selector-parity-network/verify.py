#!/usr/bin/env python3
"""Replay actual selector tightening and construct two exact-ten parity networks."""
import argparse,json
from itertools import combinations
from pathlib import Path
from rotation_replay import edge,verify_pages
from selector_replay import pocket,word
D=Path(__file__).parent;K=lambda U:set(combinations(sorted(U),2))
records=json.loads((D/'drawings.json').read_text())
old={};fresh={}
for d in records:
    F,n,x,O=pocket(d['old']);Q=set.union(*verify_pages(d));P=set(map(tuple,d['drawn']))
    assert Q==F|P and all(x in e for e in P) and all(set(e)-{x}<=O for e in P)
    assert len(Q)==len(F)+len(P)
    T=O-{u for e in P for u in e};assert sorted(T)==d['effective'] and K(T)<=Q
    assert all(d['word'][u]!=d['word'][v]for u,v in Q)
    # Same full cap as on the old graph; the actual edges now drawn cannot
    # be matches. All other outlets remain real and form a clique.
    for u in T:
        h=word(n,Q|{edge(x,v)for v in set(T)-{u}},9)
        assert h and h[x]==h[u]
    old[len(O)]=d['old'];fresh[len(T)]=d
    print('native exact nine selector',n,len(Q),'outlets',sorted(T),'every outlet reachable')

def regular(m):
    return {edge(i,(i+t)%m)for i in range(m)for t in (1,3)}

def mixed(m):
    A={edge(i,(i+1)%m)for i in range(m)}|{(0,7),(0,14)}
    U=sorted(set(range(1,m))-{7,14});a=len(U)//2
    return A|{edge(u,v)for u,v in zip(U[:a],U[a:])}

def network(H,S,m):
    T=list(range(m));assert m%2==1 and not any(K(A)<=H for A in combinations(T,3))
    N=[sorted(v for v in set(T)-{u}if edge(u,v) in H)for u in T]
    Q=H|set().union(*(K(U)for U in N))
    c={};notdone=set(T)
    while notdone:
        x=max(notdone,key=lambda x:(len({c[u]for u in c if edge(u,x)in Q}),sum(x in e for e in Q),-x))
        shade=set(c[u]for u in c if edge(u,x)in Q);c[x]=min(set(range(10))-shade);notdone.remove(x)
    w=[c[i]for i in T];pos=m;F=set();M=[]
    for i,U in enumerate(N):
        d=S[len(U)];p=d['root'];n=d['n'];O=d['effective']
        assert len(set(d['word'][u]for u in O))==len(O)
        A=dict(zip([p]+O,[i]+U));A.update(zip((u for u in range(n)if u not in A),range(pos,pos+n-len(A))))
        pos+=n-1-len(U)
        E=set.union(*map(lambda p:set(map(tuple,p)),d['pages']))
        F|={edge(A[u],A[v])for u,v in E}
        z={d['word'][u]:c[A[u]]for u in O}
        U0=sorted(set(range(9))-set(z));U1=sorted(set(range(10))-{c[i]}-set(z.values()))
        z.update(zip(U0,U1,strict=True))
        w.extend(z[d['word'][u]]for u in sorted(A,key=A.get)if A[u]>=m)
        M.append(A)
    assert len(w)==pos and all(w[u]!=w[v]for u,v in F)
    # Each logical vertex must copy a neighbour. Its neighbours are an
    # actual clique in its selector, so it copies only one. Equal-colour
    # logical edges then form a perfect matching, impossible at odd order.
    assert not any(K(U)<=F for U in combinations(T,9))
    print('exact ten, no split claimed',pos,len(F),'Euler slack',6*pos-12-len(F),'logical order',m)
    return dict(n=pos,edges=sorted(F),word10=w,partners=sorted(H),mappings=M)

a=argparse.ArgumentParser();a.add_argument('--output-dir',type=Path);args=a.parse_args()
for k,H in [('regular',regular(21)),('mixed',mixed(21))]:
    R=network(H,old,21)
    if args.output_dir:
        args.output_dir.mkdir(parents=True,exist_ok=True)
        (args.output_dir/f'{k}.json').write_text(json.dumps(R,separators=(',',':'))+'\n')
