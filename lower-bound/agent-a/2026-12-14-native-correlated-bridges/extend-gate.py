"""Try a positive nine-colour certificate, never a planarity verdict.

Usage: python extend-gate.py TARGET.json
The old base, in its exact labels, must be one of this packet's two graphs.
A null result means out of scope. Only connected nonempty exteriors are tried.
"""
import json
import sys
from pathlib import Path

def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def try_word(target, old, words):
    n,h=target['n'],old['n']
    if n<=h:return None
    E=set(map(tuple,target['edges']))
    if any(not 0<=a<b<n for a,b in E):
        raise ValueError('require simple, sorted, zero-based edge pairs')
    if {e for e in E if e[1]<h}!=set(map(tuple,old['edges'])):return None
    N=[set()for _ in range(n)]
    for a,b in E:N[a].add(b);N[b].add(a)
    X=set(range(h,n))
    if any(len(N[x])>9 for x in X):return None
    for x in sorted(X):
        order=[x];seen={x}
        for y in order:
            for z in sorted(N[y]&X-seen):seen.add(z);order.append(z)
        if seen!=X:return None
        for w in words:
            if len(w)!=h or not all(w[a]!=w[b]for a,b in E if b<h):continue
            contacts=N[x]-X
            if len(N[x])==9 and len({w[a]for a in contacts})==len(contacts):continue
            col=list(w)+[-1]*(n-h)
            for y in reversed(order):
                forbidden={col[z]for z in N[y]}
                col[y]=min(set(range(9))-forbidden)
            assert all(0<=c<9 for c in col) and all(col[a]!=col[b]for a,b in E)
            return col
    return None

def main():
    targets=[json.loads(Path(p).read_text())for p in sys.argv[1:]] or read('native-bridges.json')
    bases=[x['base']for x in read('native-bridges.json')]
    words=read('whole-coverage.json')
    for t in targets:
        w=next((w for b,W in zip(bases,words)if (w:=try_word(t,b,W))),None)
        if not sys.argv[1:]:assert w is not None
        print(json.dumps({'verdict':'NINE-COLOURABLE','word9':w} if w is not None else {'verdict':'OUT-OF-SCOPE'}))
if __name__=='__main__':main()
