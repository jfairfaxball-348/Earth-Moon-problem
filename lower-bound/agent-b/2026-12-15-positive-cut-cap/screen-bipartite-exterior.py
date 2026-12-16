"""Return a literal nine-word for an identified fixed-owner bipartite exterior."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FILES=[(28,'third-private-fold-28-142.json'),(29,'two-private-folds-29-152.json'),(39,'two-private-folds-39-207.json')]
def screen(d):
    def edges(rows,n):
        q=[tuple(e) for e in rows]
        if len(q)!=len(set(q)) or any(len(e)!=2 or not all(type(v)==int for v in e) or not 0<=e[0]<e[1]<n for e in q):
            raise ValueError('not a simple edge list')
        return set(q)
    try:
        N=d['n']
        P=[edges(p,N)for p in d['pages']]
        E=edges(d['edges'],N)
        if len(P)!=2 or P[0]&P[1] or P[0]|P[1]!=E:raise ValueError('not a two-page edge partition')
    except (KeyError,TypeError,ValueError):
        return {'status':'OUT-OF-SCOPE','reason':'requires two labelled simple pages'}
    for n,name in FILES:
        if N<n:continue
        board=json.loads((ROOT/name).read_text())
        p=[{e for e in page if e[1]<n}for page in P]
        q=[set(map(tuple,page)) for page in board['pages']]
        if p!=q and p!=q[::-1]:continue
        w=json.loads((ROOT/f'star-bank-core-{n}.json').read_text())['word9']
        adj={v:[] for v in range(n,N)}
        forbidden={v:set() for v in adj}
        for u,v in E:
            if u>=n:adj[u].append(v);adj[v].append(u)
            elif v>=n:forbidden[v].add(w[u])
        side={}
        for v in adj:
            if v in side:continue
            stack=[v];side[v]=0
            while stack:
                z=stack.pop()
                for t in adj[z]:
                    if t not in side:side[t]=1-side[z];stack.append(t)
                    elif side[t]==side[z]:return {'status':'OUT-OF-SCOPE','reason':'exterior is not bipartite'}
        if any(len(S)==8 for S in forbidden.values()):
            # The certificate says at least one supplied page would fail planarity.
            # This public screen promises a colouring only when a literal word is constructed.
            return {'status':'NO-COLOUR-WITNESS','reason':'archived eight-word sees a rainbow exterior star; supplied pages cannot both be planar'}
        out=list(w)+[8 if side[v]==0 else min(set(range(8))-forbidden[v]) for v in range(n,N)]
        assert len(out)==N and all(out[u]!=out[v] for u,v in E)
        return {'status':'NINE','word9':out,'scope':name}
    return {'status':'OUT-OF-SCOPE','reason':'not an archived induced board with fixed page ownership'}
