"""Build a pair of triangulations. Uses the Python standard library only."""
import itertools as it
import json
import random
from pathlib import Path
from collections import Counter
from functools import lru_cache

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "blocks.json").read_text())
TILE, CAP = DATA["rotations"]
PORTS = [[[0,3,2,6], [0,9,5,3]], [[0,4,9,7], [1,8,5,10]]]
ENDS = [[0,12,13], [3,10,23]]
NINE = list(it.combinations(range(12),9))
T = len(NINE)
N = T * 11 + 84
CYC = DATA["cycle"]
MODES = [[[i] for i in range(6)] + [[c[0]], [c[1],c[3]], [c[2],c[4]]]
         for j in range(5) for c in [CYC[j:]+CYC[:j]]]
CAP_GROUPS = [[i for i,c in enumerate(DATA["six"]) if c == k] for k in range(1,7)]


def start(t):
    return t*11 if t < T else 11*T+(t-T)*42


def face_cycles(rot):
    seen = set()
    for i, row in enumerate(rot):
        for j in row:
            if (i,j) in seen:
                continue
            u,v = i,j
            f = []
            while (u,v) not in seen:
                seen.add((u,v))
                f.append(u)
                u,v = v,rot[v][rot[v].index(u)-1]
            assert (u,v) == (i,j)
            yield f


@lru_cache(None)
def rings(n,m):
    # Follow both face boundaries in opposite directions in the annulus.
    found = {}
    for steps in it.combinations(range(n+m),n):
        for offset in range(m):
            a,b = 0,offset
            p = []
            for i in range(n+m):
                p.append((a % n,b % m))
                if i in steps:
                    a += 1
                else:
                    b -= 1
            if len(set(p)) != n+m:
                continue
            da = tuple(sum(a == u for a,b in p) for u in range(n))
            db = tuple(sum(b == v for a,b in p) for v in range(m))
            found[tuple(sorted(p))] = (da,db,p)
    return list(found.values())


def rotation(tris, order=N):
    succ = [{} for _ in range(order)]
    for a,b,c in tris:
        for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:
            assert k not in succ[j]
            succ[j][k] = i
    result = []
    for s in succ:
        u = min(s)
        row = [u]
        while s[row[-1]] != u:
            row.append(s[row[-1]])
            assert len(row) <= len(s)
        assert len(row) == len(s)
        result.append(row)
    return result


def layer(z, order, types, rng):
    triangles = []
    for t in range(T+2):
        block = TILE if t<T else CAP
        for f in face_cycles(block[z]):
            if len(f)==3 and (t<T or set(f)!=set(ENDS[z])):
                triangles.append([start(t)+v for v in f])
    def socket(t, right):
        if t>=T:
            return ENDS[z],-1
        i = int(right) ^ types[t]
        return PORTS[z][i], 2*z+i
    for t,u in it.pairwise([T]+order+[T+1]):
        x,i = socket(t,True)
        y,j = socket(u,False)
        # Local restrictions ensure each rim vertex picks up >=3 extra edges.
        def suitable(k,p):
            if k<0:
                return True
            if k==0:
                return p[3]>=3
            if k==1:
                return p[1]>=2
            if k==2:
                return p[3]>=3
            return p[1]>=3 and p[3]>=3
        choices = [p for a,b,p in rings(len(x),len(y)) if suitable(i,a) and suitable(j,b)]
        if not choices:
            raise ValueError((i,j))
        p = rng.choice(choices)
        for (a,b),(c,d) in it.pairwise(p+p[:1]):
            if a == c:
                triangles.append([start(t)+x[a],start(u)+y[d],start(u)+y[b]])
            else:
                triangles.append([start(t)+x[a],start(t)+x[c],start(u)+y[b]])
    return rotation(triangles)


def make_graph(seed):
    rng = random.Random(seed)
    earth = list(range(T))
    rng.shuffle(earth)
    avoid = {frozenset(t) for t in it.pairwise([T]+earth+[T+1])}
    moon = earth[:]
    while any(frozenset(t) in avoid for t in it.pairwise([T]+moon+[T+1])):
        rng.shuffle(moon)
    # Each C is joined to C or an end triangle. D always meets D.
    types = {t:rng.randrange(2) for t in earth}
    other = {t:j%2 for j,t in enumerate(moon)}
    return [layer(0,earth,types,rng),layer(1,moon,other,rng)],earth


def match(options,rng):
    owner = {}
    def augment(i,seen):
        for c in options[i]:
            if c not in seen:
                seen.add(c)
                if c not in owner or augment(owner[c],seen):
                    owner[c] = i
                    return True
        return False
    for i in sorted(range(len(options)), key=lambda j:len(options[j])):
        if not augment(i,set()):
            return None
    assigned = [-1]*len(options)
    for c,i in owner.items():
        assigned[i] = c
    return assigned


def assign(adj,t,palette,word,rng):
    base = start(t)
    options = MODES[:] if t<T else [CAP_GROUPS]
    rng.shuffle(options)
    for parts in options:
        choices = []
        for row in parts:
            banned = {word[u] for v in row for u in adj[base+v]}
            possible = [c for c in palette if c not in banned]
            rng.shuffle(possible)
            choices.append(possible)
        colours = match(choices,rng)
        if colours:
            for c,row in zip(colours,parts):
                for i in row:
                    word[base+i] = c
            return True
    return False


def colour(adj,earth,rng,restricted):
    for _ in range(25):
        word = [-1]*N
        if all(assign(adj,t,NINE[t] if restricted and t<T else range(12 if restricted else 9),word,rng)
               for t in [T]+earth+[T+1]):
            return word
    raise RuntimeError("No colouring found in these trials. Status unknown.")


def build(seed=1213):
    rr,order = make_graph(seed)
    adj = [set(x+y) for x,y in zip(*rr)]
    rng = random.Random(seed)
    twelve = colour(adj,order,rng,True)
    nine = colour(adj,order,rng,False)
    record = {"num_vertices":N,"seed":seed,"rotations":[dict(enumerate(r)) for r in rr],
              "coloring":nine,"twelve":twelve}
    for z,r in enumerate(rr):
        record['edges_part'+str(z+1)] = [(i,j) for i,nbr in enumerate(r) for j in sorted(nbr) if i<j]
    return record


if __name__ == "__main__":
    out = build()
    (HERE/"graph.json").write_text(json.dumps(out,separators=(',',':'))+'\n')
    print("Created graph.json")
