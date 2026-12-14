"""Overlapping variant with 110 shared vertices. No dependency on the family theorem."""
from build import (T, TILE, CAP, MODES, CAP_GROUPS, NINE, PORTS, HERE, rotation,
                   match, face_cycles, rings)
import itertools as it
import json
import random
import sys

COUNT = 21*(T//2)+84
BOUNDARY = [[0,12,13], [3,19,10,23]]


def site(t,i):
    if t>=T:
        return 21*(T//2)+42*(t-T)+i
    return 21*(t//2)+(10*(t%2)+i if i else 0)


def layer(z,path,rng):
    tris = []
    for t in range(T+2):
        for f in face_cycles((TILE if t<T else CAP)[z]):
            if len(f)==3 and (t<T or not set(f)<=set(BOUNDARY[z])):
                tris.append([site(t,v) for v in f])
    # The first face of each tile is glued to its mate at vertex zero.
    # Fill the sector with two fans whose tips are the two last vertices.
    for t in range(0,T,2):
        x,y = [[site(u,v) for v in PORTS[z][0]] for u in (t,t+1)]
        assert x[0]==y[0]
        for a,b in [(x,y),(y,x)]:
            tris.extend([[a[0],a[1],b[3]], [a[1],a[2],b[3]], [a[2],a[3],b[3]]])
    def boundary(t):
        return [site(t,v) for v in (PORTS[z][1] if t<T else BOUNDARY[z])]
    sequence = [T]+path+[T+1]
    for t,u in zip(sequence[::2],sequence[1::2]):
        x,y = boundary(t),boundary(u)
        def fits(t,a):
            return t>=T or (a[1]>=2 if z==0 else a[1]>=3 and a[3]>=3)
        choices = [p for a,b,p in rings(len(x),len(y)) if fits(t,a) and fits(u,b)]
        p = rng.choice(choices)
        for (a,b),(c,d) in it.pairwise(p+p[:1]):
            tris.append([x[a],y[d],y[b]] if a==c else [x[a],x[c],y[b]])
    return rotation(tris,COUNT)


def links(path):
    return {frozenset((i//2 if i<T else i for i in pair))
            for pair in it.pairwise([T]+path[::2]+[T+1])}


def random_path(rng):
    order = list(range(T//2))
    rng.shuffle(order)
    return [v for t in order for j in [rng.randrange(2)] for v in (2*t+j,2*t+1-j)]


def paint(adj,path,rng,palettes):
    k = 12 if palettes else 9
    word = [-1]*COUNT
    for t in [T]+path+[T+1]:
        modes = MODES[:] if t<T else [CAP_GROUPS]
        rng.shuffle(modes)
        allowed = set(palettes[t]) if palettes and t<T else set(range(k))
        for mode in modes:
            opts = []
            for group in mode:
                labels = [site(t,v) for v in group]
                colours = allowed - {word[w] for u in labels for w in adj[u]}
                if group==[0] and t<T:
                    if palettes:
                        colours.intersection_update(palettes[t^1])
                    if word[labels[0]]>=0:
                        colours.intersection_update([word[labels[0]]])
                possible = sorted(colours)
                rng.shuffle(possible)
                opts.append(possible)
            result = match(opts,rng)
            if result:
                for c,group in zip(result,mode):
                    for v in group:
                        word[site(t,v)] = c
                break
        else:
            return None
    return word


def build(seed):
    rng = random.Random(seed)
    a,b = random_path(rng),random_path(rng)
    while links(a) & links(b):
        b = random_path(rng)
    rr = [layer(0,a,rng),layer(1,b,rng)]
    adj = [set(x+y) for x,y in zip(*rr)]
    record = {"num_vertices":COUNT,"seed":seed,"rotations":[dict(enumerate(r)) for r in rr]}
    for z,r in enumerate(rr):
        record["edges_part"+str(z+1)] = [(i,j) for i,nbr in enumerate(r) for j in sorted(nbr) if i<j]
    for key in ("twelve","coloring"):
        for trial in range(25):
            allowed = NINE[:] if key=="twelve" else []
            rng.shuffle(allowed)
            word = paint(adj,a,rng,allowed)
            if word:
                record[key] = word
                break
        else:
            raise RuntimeError(f"Seed {seed}, {key} unresolved")
    return record


if __name__=="__main__":
    import verify
    from contextlib import redirect_stdout
    from io import StringIO
    limit = int(sys.argv[1]) if len(sys.argv)>1 else 1
    for seed in range(limit):
        result = build(seed)
        text = json.dumps(result,separators=(",",":"))+"\n"
        r = json.loads(text)
        with redirect_stdout(StringIO()):
            pages,e = verify.check_layers(r,COUNT)
            verify.check_palette(r,COUNT,e)
            verify.check_overlap(pages)
        if seed == 0:
            (HERE/"overlap.json").write_text(text)
    print("Verified",limit,"overlap constructions. Wrote seed zero to overlap.json.")
