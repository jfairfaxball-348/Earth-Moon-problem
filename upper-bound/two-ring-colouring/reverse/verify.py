"""Independent, standard-library verification of graph.json. Does not import the builder."""
import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Use Python without -O.")


def sphere(n, rows, edges):
    assert len(rows)==n and set(rows)=={str(i) for i in range(n)}
    rot = [rows[str(i)] for i in range(n)]
    darts = set()
    for i,row in enumerate(rot):
        assert len(row)==len(set(row)) and row
        assert all(type(j) is int and 0<=j<n and i!=j for j in row)
        darts.update((i,j) for j in row)
    assert darts == edges | {(v,u) for u,v in edges}
    reached = {0}
    todo = [0]
    while todo:
        for v in rot[todo.pop()]:
            if v not in reached:
                reached.add(v)
                todo.append(v)
    assert len(reached)==n
    # Walk each face of the orientable rotation system.
    faces = 0
    while darts:
        first = dart = next(iter(darts))
        size = 0
        while dart in darts:
            darts.remove(dart)
            i,j = dart
            dart = (j,rot[j][rot[j].index(i)-1])
            size += 1
        assert dart==first and size==3
        faces += 1
    assert n-len(edges)+faces==2
    return faces


def check_layers(data,n):
    pages = []
    for i in [0,1]:
        pairs = data["edges_part"+str(i+1)]
        assert all(type(u) is type(v) is int and 0<=u<v<n for u,v in pairs)
        edges = set(map(tuple,pairs))
        assert len(edges)==len(pairs)==3*n-6
        faces = sphere(n,data["rotations"][i],edges)
        print("Layer",i+1,"  vertices",n," edges",len(edges)," triangular faces",faces)
        pages.append(edges)
    assert pages[0].isdisjoint(pages[1])
    edges = pages[0] | pages[1]
    d = Counter(v for pair in edges for v in pair)
    assert len(d)==n and min(d.values())==11
    print("Disjoint layers. Union edges",len(edges)," minimum degree",min(d.values()))
    return pages,edges


def check_palette(data,n,edges):
    for word,k in [("coloring",9),("twelve",12)]:
        c = data[word]
        assert len(c)==n and all(type(i) is int for i in c)
        assert set(c)==set(range(k))
        assert all(c[u]!=c[v] for u,v in edges)
        print("Verified all edges with",k,"colours.")
    ring = [7,9,6,8,10]
    tile = {tuple(sorted((u,v))) for u,v in zip(ring,ring[1:]+ring[:1])}
    tile.update((u,v) for u in range(6) for v in range(u+1,11))
    assert len(tile)==50
    tested = set()
    for t in range(220):
        base = 11*t if n==2504 else (t//2)*21
        labels = [base]+[base+v+(0 if n==2504 else 10*(t%2)) for v in range(1,11)]
        actual = {(u,v) for u,v in combinations(range(11),2) if (labels[u],labels[v]) in edges}
        assert actual==tile
        colours = frozenset(data["twelve"][v] for v in labels)
        assert len(colours)==9
        tested.add(colours)
    assert tested==set(map(frozenset,combinations(range(12),9)))
    # Each checked tile requires nine colours by the join and the odd cycle.
    # Taking a subset of its nine classes keeps the exact corresponding rank.
    totals = Counter()
    for k in range(1,13):
        for q in combinations(range(12),k):
            s = set(q)
            assert any(len(s.intersection(t)) == min(9,k) for t in tested)
            totals[min(9,k)] += 1
    assert sum(totals.values()) == 4095
    print("Found 220 distinct nine-colour palettes with a full K6 joined to C5.")
    print("Certified all 4095 nonempty class unions. Counts by chromatic number",dict(totals))


def check_structure(pages):
    # Check the exact graph fits the all-order theorem independently of its nine-word.
    faces = [(0,3,2,6),(0,9,5,3),(0,4,9,7),(1,8,5,10)]
    def locate(v):
        if v<2420:
            return divmod(v,11)
        t,x = divmod(v-2420,42)
        return 220+t,x
    used = defaultdict(set)
    contacts = set()
    cap_vertices = defaultdict(set)
    cap_local = defaultdict(list)
    for p in pages:
        links = defaultdict(list)
        for u,v in p:
            a,i = locate(u)
            b,j = locate(v)
            if a!=b:
                links[a,b].append((i,j))
            elif a>=220:
                cap_local[a].append((i,j))
        assert len(links)==221
        adj = defaultdict(list)
        for (a,b),link in links.items():
            assert (a,b) not in contacts
            contacts.add((a,b))
            adj[a].append(b)
            adj[b].append(a)
            assert a<220 and len(link)==(8 if b<220 else 7)
            for t,pairs in [(a,link),(b,[(j,i) for i,j in link])]:
                row = defaultdict(set)
                for i,j in pairs:
                    row[i].add(j)
                if t>=220:
                    assert len(row)==3 and not cap_vertices[t].intersection(row)
                    cap_vertices[t].update(row)
                    continue
                f, = [idx for idx,face in enumerate(faces) if set(row)==set(face)]
                assert f not in used[t]
                used[t].add(f)
                seq = tuple(len(row[i]) for i in faces[f])
                assert all(1<=e<=4 for e in seq)
                if f in (0,2):
                    assert seq[-1]>=3
                if f==3:
                    assert seq==(1,3,1,3) and row[1].isdisjoint(row[5])
                    col = Counter(j for i,j in pairs)
                    assert sorted(col.values())==[1,1,3,3]
                    partner = next(face for face in faces if set(face)==set(col))
                    assert tuple(col[i] for i in partner) in ((1,3,1,3),(3,1,3,1))
        assert all(len(adj[t])==(2 if t<220 else 1) for t in range(222))
        reached = {220}
        todo = [220]
        while todo:
            for t in adj[todo.pop()]:
                if t not in reached:
                    reached.add(t)
                    todo.append(t)
        assert len(reached)==222
    assert all(len(used[t])==4 for t in range(220))
    # A fixed six-colouring of each end block separates its six attachment vertices.
    six = [6,1,4,2,1,3,6,6,4,6,5,4,4,1,4,2,5,2,2,4,5,1,3,3,5,4,5,3,6,4,2,2,3,1,2,3,5,4,1,1,2,6]
    for t in (220,221):
        assert all(six[u]!=six[v] for u,v in cap_local[t])
        assert len(cap_vertices[t])==6 and len({six[v] for v in cap_vertices[t]})==6
    print("Both chains, the four interfaces of each tile and both end blocks verified.")


def check_overlap(pages):
    # Each pair contains two copies of the tile with a common vertex zero.
    def locate(v):
        if v<2310:
            return divmod(v,21)
        block,i = divmod(v-2310,42)
        return 110+block,i

    boundaries = [[0,9,5,3],[1,8,5,10]]
    fans = [{(2,16),(3,16),(6,12),(6,13),(6,16)},
            {(4,17),(7,14),(7,17),(7,19),(9,17)}]
    cap_vertices = defaultdict(set)
    cap_local = defaultdict(list)
    for z,p in enumerate(pages):
        links = defaultdict(list)
        pair_edges = defaultdict(set)
        for u,v in p:
            a,i = locate(u)
            b,j = locate(v)
            if a!=b:
                links[a,b].append((i,j))
            elif a>=110:
                cap_local[a].append((i,j))
            elif 0<i<=10<j:
                pair_edges[a].add((i,j))
        assert all(pair_edges[t]==fans[z] for t in range(110))
        assert len(links)==111
        used = defaultdict(set)
        adj = defaultdict(list)
        for (a,b),link in links.items():
            assert a<110 and len(link)==(7 if b>=110 and z==0 else 8)
            adj[a].append(b)
            adj[b].append(a)
            for t,pairs in [(a,link),(b,[(j,i) for i,j in link])]:
                number = Counter(i for i,_ in pairs)
                assert max(number.values())<=4
                if t>=110:
                    assert len(number)==3+z and not cap_vertices[t].intersection(number)
                    cap_vertices[t].update(number)
                    continue
                side, = [s for s in [0,1] if set(number)=={v+10*s if v else 0 for v in boundaries[z]}]
                assert side not in used[t]
                used[t].add(side)
                if z==1:
                    assert [number[10*side+v] for v in boundaries[z]]==[1,3,1,3]
        assert all(used[t]=={0,1} for t in range(110))
        assert all(len(adj[t])==(2 if t<110 else 1) for t in range(112))
        seen = {110}
        todo = [110]
        while todo:
            for t in adj[todo.pop()]:
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
        assert len(seen)==112
    six = [6,1,4,2,1,3,6,6,4,6,5,4,4,1,4,2,5,2,2,4,5,1,3,3,5,4,5,3,6,4,2,2,3,1,2,3,5,4,1,1,2,6]
    for t in (110,111):
        assert all(six[u]!=six[v] for u,v in cap_local[t])
        assert len(cap_vertices[t])==7
        assert max(Counter(six[v] for v in cap_vertices[t]).values())<=2
    print("Verified the paired tiles, both paths of pairs and both end blocks.")


if __name__=="__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("graph.json")
    obj = json.loads(path.read_text())
    n = obj["num_vertices"]
    assert n in (2504,2394)
    layers,edges = check_layers(obj,n)
    check_palette(obj,n,edges)
    if n==2504:
        check_structure(layers)
    else:
        check_overlap(layers)
