"""Exact independently replayable lower bounds on native four-port cut demands."""
from itertools import combinations
from pathlib import Path
import contextlib,io,runpy

ROOT=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    env=runpy.run_path(str(ROOT/'replay-positive-transfer.py'))
globals().update({a:env[a]for a in ('load','colour','verify','base','pairs')})
d=load(ROOT/'two-demand-positive-transfer.json')
E,P=verify(d,(21,99),[50,49]);F=pairs(d['missing']);pins=sum(d['pairs'],[])
assert pins==list(range(17,21)) and len(F)==17
assert {e for e in E if e[1]<17}==base-F
for a,b in d['pairs']:
    assert all(not(a in e) for e in P[1]) and all(not(b in e) for e in P[0])
    assert all(int((u,a)in E)+int((u,b)in E)==1 for u in range(17))
def partitions(k,w=()):
    if len(w)==k:yield ''.join(map(str,w));return
    for c in range(max(w,default=-1)+2):yield from partitions(k,w+(c,))
def extends(E,pins,pattern,colors=9):
    N=21;neighbors=[[]for _ in range(N)]
    for u,v in E:neighbors[u].append(v);neighbors[v].append(u)
    w=[-1]*N;forbidden=[0]*N;full=(1<<colors)-1
    for u,c0 in zip(pins,pattern):
        c=int(c0)
        if forbidden[u]>>c&1:return False
        w[u]=c
        for v in neighbors[u]:forbidden[v]|=1<<c
    U=set(range(N))-set(pins)
    def rec(live):
        if not U:return True
        u=max(U,key=lambda u:(forbidden[u].bit_count(),len(neighbors[u]),-u))
        avail=full & ~forbidden[u]
        # Unused hues are interchangeable; branch once for that entire orbit.
        if live<colors:avail &= (1<<(live+1))-1
        U.remove(u)
        while avail:
            b=avail&-avail;avail^=b;c=b.bit_length()-1
            changed=[v for v in neighbors[u]if not(forbidden[v]&b)]
            for v in changed:forbidden[v]|=b
            ok=rec(max(live,c+1))
            for v in changed:forbidden[v]^=b
            if ok:U.add(u);return True
        U.add(u)
        return False
    return rec(max(map(int,pattern))+1)
W=load(ROOT/'two-demand-minima.json');assert set(W)==set(partitions(4))
checks=0
for z,item in W.items():
    w=item['w'];k=item['count'];colour(w,21,E)
    assert ''.join(str(w[u])for u in pins)==z
    assert sum(w[u]==w[v]for u,v in F)==k
    if k:
        for allowed in combinations(sorted(F),k-1):
            assert not extends(E|(F-set(allowed)),pins,z),(z,allowed,k)
            checks+=1
assert W['0011']['count']==3 and W['0000']['count']==1 and W['0101']['count']==2
print(f'21/99 two-demand transfer: exact minima on all 15 partitions; {checks} independent checks')
