"""Standalone planarity and exact comparison replay for modified marked forks."""
from pathlib import Path
from itertools import combinations
import json
from rotation import rotation,e
D=json.loads(Path(__file__).with_name('certificate.json').read_bytes())
def P(z):
    F=[]
    for seq,R in zip(z['pages'],z['rot'],strict=True):
        assert len(R)==z['n']
        p=set(map(tuple,seq));assert len(p)==len(seq)
        rotation(R,p);F.append(p)
    assert len(F)==2 and not F[0]&F[1]
    return F
def k(V):return set(combinations(sorted(V),2))
def bits(W,F):return sum((W[a]==W[b])<<i for i,(a,b)in enumerate(F))
def profile(n,E,F):
    adj=[set()for _ in range(n)]
    for a,b in E:
        adj[a].add(b); adj[b].add(a)
    anchor=next((c for sz in range(8,4,-1) for c in combinations(range(n),sz) if k(c)<=E),())
    w=[-1]*n
    for i,j in enumerate(anchor):w[j]=i
    out={}
    def style(U):
        if not U:
            out.setdefault(bits(w,F),w[:]);return
        b=max(U,key=lambda t:(len({w[s]for s in adj[t]if w[s]>=0}),len(adj[t]),-t))
        off={w[u]for u in adj[b]if w[u]>=0}
        for color in sorted(set(range(9))-off):
            w[b]=color;style(U-{b});w[b]=-1
    style(set(range(n))-set(anchor))
    return out
def check(z,Q,F):
    E=Q[0]|Q[1]
    assert tuple(F[2])==(1,8) and tuple(F[3])==(1,11)
    assert (8,11)in E and z['n']==len(z['rot'][0])
    W={int(m):w for m,w in z['words'].items()}
    for v,w in W.items():
        assert len(w)==z['n'] and all(0<=a<9 for a in w)
        assert bits(w,F)==v and all(w[a]!=w[b]for a,b in E)
    assert set(W)==set(profile(z['n'],E,F))
    assert {m>>2 for m in W if m&3==1}=={1,2}
    assert all((m>>2).bit_count()<=1 for m in W)
    print(z['n'],list(map(len,Q)),sorted(W),'exact; conditional XOR on actual mark 1')
for z in D['clones']:
    Q=P(z);A=P(z['source']);a=z['split'];h=z['phase'];M=set(map(tuple,z['moved']))
    assert M and M<A[h] and all(a in f for f in M)
    R=[set(p)for p in A];R[h]-=M
    R[h]|={e(v if u==a else u,13)for u,v in M}|{(8,11)}
    if 'forced_release' in z:R[z['forced_release']].add((1,10))
    assert Q==R and z['n']==14
    assert z['ports']==[[a,13],[1,10],[1,8],[1,11]]
    check(z,Q,z['ports'])
for z in D['leaf']:
    Q=P(z);A=P(z['source']);a,b=z['authority_hole']
    assert 2<=a<b<8 and z['new_leaf_edge']==[b,13] and (b,13) in Q[z['leaf_phase']]
    assert Q[0]|Q[1]==((A[0]|A[1])-{(a,b)})|{(8,11),(b,13)}
    assert z['flags']==[[a,13],[1,10],[1,8],[1,11]]
    check(z,Q,z['flags'])
for z in D['pentagon']:
    Q=P(z);A=P(D['source']);a,b,t=z['a'],z['b'],z['t']
    core=set(range(8))-{a,b,t}
    E=(A[0]|A[1]|{(8,11)})-{e(a,b)}
    E|={e(13,u)for u in core|{a,14}}|{e(14,u)for u in core|{b}}
    E-=set(map(tuple,z['removed']))
    assert Q[0]|Q[1]==E
    assert z['flags']==[[a,14],[1,10],[1,8],[1,11]]
    check(z,Q,z['flags'])
assert any(D[k]for k in ('clones','leaf','pentagon'))
