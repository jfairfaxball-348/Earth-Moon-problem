# Mission 013 — dense frame obstruction, two genuine overlaps, and slack repair

7 December 2026. Agent C continuation of Mission 012. Source: Agent B PR #550, merged ad6aec204f4aa473541ff7032e387df5eb6b6176; Agent A replay 2734e8caa05e3257f1ae8ecf367286a43731c920. No ten-chromatic biplanar witness; established interval 9 <= chi_2 <= 12 unchanged.

## New exact exclusion of the 54/309 original quotient

Let F be a frame on n >= 6 vertices. A missing pair a,b is called bad if some donor D disjoint from F is covered by the two neighborhoods N(a),N(b) and the cone over D is nonbiplanar. Donors may overlap each other. In a two-page partition, a bad pair must be separated in at least one frame page: otherwise identify a,b via a frame-only path in each page, retaining the donor and its attachments, producing planar pages covering the cone. More precisely at least one gadget page has a nonplanar terminal identification, so that page cannot contain a frame-only path.

If |E(F)| > 6n-18, at least one frame page is connected, since disconnected planar pages have at most 3n-9 edges each. If |E(F)| > 6n-17, any disconnected frame page must consist of a component on n-1 vertices and a singleton: without a component on n-1 vertices the maximum is 3n-11 (n-2 plus a 2-vertex component), so two pages could cover at most 6n-17. Thus above 6n-17 all bad pairs must share a common endpoint (the isolated vertex in the unique disconnected page). These bounds apply for n>=6; the maximum disconnected-component counts follow by summing 0,1,3s-6 for component orders 1,2,s>=3.

For Agent B's 54/309 exact-ten quotient:
- frame labels 0..12, 63 edges; n=13, 6n-17=61.
- compact donor of probe 11: labels 17,18,36,38,39,40,41,42,43,44,45; 11 vertices, 50 edges; cone 12/61, exceeding cap 60.
- compact donor of probe 12: labels 19,20,28,46,47,48,49,50,51,52,53; 11 vertices, 50 edges, same bad cone.
- bad missing pairs (11,4),(12,1),(12,3),(12,4), verified full coverage of each literal donor. No common endpoint.
Hence NOT BIPLANAR, irrespective of the two genuine shared sites. The full 62-label proper-nine lift with 154+155 edges was independently replayed and remains valid. This is an original-quotient exclusion, not an exclusion of arbitrary four-probe/rim architectures.

Independent DSATUR exact search on the literal source induced subgraphs returned no six-colouring of right bank (12 nodes), and no eight-colouring of donors (118918,11,11 nodes). The stored ten-word passed. Thus the colouring premise is independently supported as well.

## Direct-contact replacements: exact finite closure

Replace a direct probe-right edge by edges from that right vertex to all of the probe's currently omitted donor vertices. This maintains the structural no-nine argument. For this source there are 25 possible single replacements (9 roomy probe choices, 16 compact choices), all preserve the supplied ten-word, and all fit Euler. Every one gives 62 frame edges, hence the same common-endpoint obstruction. The compact donors' four original bad pairs remain.

Any two replacements within the edge budget must both use compact probes (each adds one net edge; a roomy replacement adds three). All 120 two-compact replacements give n=54,m=311, frame 61. All pass the necessary component-capacity screen with components {11,12} and the other 11 frame labels on the disconnected page, but this is not a positive split. All 560 three-compact replacements give 54/312, frame 60. No larger replacement set fits Euler.

A stronger exact exclusion applies: a graph with 6n-13 edges and two planar pages has one triangulation and one page with exactly one quadrilateral face, all other faces triangular. Both pages must be connected and bridgeless; a disconnected page has deficit at least 3, and a bridge has deficit at least 2. An edge belonging to exactly one triangle in the entire graph must lie on the quadrilateral boundary, because two distinct triangular faces incident to an edge have distinct third vertices (n>=4, no isolated K3 component). Hence there are at most four such edges. At 6n-12 edges every edge belongs to at least two triangles. These are necessary conditions independent of frame splits.

Enumerated literal edge sets and triangle counts:
| replacements | count | total edges | histogram of number of edges belonging to exactly one triangle | verdict |
|---|---:|---:|---|---|
| 2 compact | 120 | 311 | 5:36, 7:54, 9:27, 11:3 | all excluded |
| 3 compact | 560 | 312 | 5:288, 7:196, 9:76 | all excluded |

Thus the entire contact-to-reserve replacement family on these 54 labels is excluded (including original and all edge-budget-feasible nonempty subsets). The bounded frame search, undertaken before the triangle result, reached 60/61 on several double variants; none of the 16 tested double variants had a complete split. For 24 triple variants, forcing {11,12} to stay separated from the other 11 vertices on one page gave best 59/60; not an exact frame exclusion.

## Genuine positive repair attempt: restore a private vertex

Undo one of the two real identifications, retaining the other. Replace three direct contacts by reserve edges. This yields eight tested 55/312 exact-ten graphs (Euler slack 6). The best bounded split is 297/312 (148+149), deficit 15, geometry UNKNOWN. The exact graph is reconstructed by taking the parent quotient map M from the #550 packet, changing M[53] from 28 to 54, then removing (0,11),(0,12),(5,12) and adding (0,17),(0,18),(0,19),(0,20),(5,19),(5,20). No loops or duplicate edges; checked ten-word is the source quotient word with colour 7 appended. The two compact donor subgraphs and roomy donor retain their no-eight structures, and coverage holds for every right vertex. Since the right bank needs seven colours and the probes form K3, no nine-word exists. Eight independent 8-second bounded annealing searches plus eight 10-second warm-start runs from the lifted edge projection (greedily planarized) gave best 15 uncovered; not an optimality statement.

The best partial partition, in lexicographic edge order (0/1 are pages, x uncovered):
```
00111100111110110010011x001x110001001010101111111110011x110001011000001x0000001100001100111100010011x0x1011000110011011100011x11001001000011001001110000000000x0000x01x11111x11x11111110111100100001110001110100100001000000100011100011110111101111101001x011011101011110111010000111110010x11110010010100x110000000100
```

## Replay

Run from repository root with Python and NetworkX. The code below reconstructs the literal source packet, checks all finite triangle counts, the colour premises by exhaustive DSATUR, and the positive partial partition. No solver UNSAT output is used as proof for the geometric exclusions.

```python
from pathlib import Path
import gzip,base64,json,itertools as I,collections
import networkx as nx
path=Path("research/ai-agent-b/2026-12-07-share-two-actual-private-sites-between-three-native-bodies/two-shared-sites.json.gz.b64")
z,p,t=json.loads(gzip.decompress(base64.b64decode(path.read_text())))[0]
q=z["target"]; M=q["homomorphism"]
def e(a,b):return tuple(sorted((a,b)))
E={e(a,b) for a,b in q["edges"]}; F={f for f in E if max(f)<13}
assert q["n"]==54 and len(E)==309 and len(F)==63
G=nx.Graph(list(E)); D={M[row[-1]]:{M[v] for v in row[:-1]} for row in p["maps"]}
assert set(D)=={10,11,12}
assert [(len(D[a]),G.subgraph(D[a]).number_of_edges()) for a in (11,12)]==[(11,50)]*2
bad=[(a,b) for a in (11,12) for b in p["right"] if not G.has_edge(a,b)]
assert set(bad)=={(11,4),(12,1),(12,3),(12,4)}
assert not set.intersection(*(set(pair) for pair in bad))
assert all(D[a]<=set(G[a])|set(G[b]) for a,b in bad)
J=z["quotient_map"]; W=[{e(a,b) for a,b in z[k]} for k in ("edges_part1","edges_part2")]
assert [len(w) for w in W]==[154,155]
assert not W[0]&W[1] and all(nx.check_planarity(nx.Graph(list(w)))[0] for w in W)
assert {e(J[a],J[b]) for a,b in W[0]|W[1]}==E
assert all(z["colouring9"][a]!=z["colouring9"][b] for a,b in W[0]|W[1])
C=q["colouring10"]
assert all(C[a]!=C[b] for a,b in E)
def colourable(G,V,k):
    V=set(V); A={v:set(G[v])&V for v in V}; C={}
    def visit(used):
        if len(C)==len(V):return True
        v=max(V-C.keys(),key=lambda v:(len({C[w] for w in A[v] if w in C}),len(A[v]),-v))
        bad={C[w] for w in A[v] if w in C}
        for c in range(min(k,used+1)):
            if c not in bad:
                C[v]=c
                if visit(max(used,c+1)):return True
                del C[v]
        return False
    return visit(0)
assert not colourable(G,p["right"],6)
assert all(not colourable(G,D[a],8) for a in D)
def covered(G,D):
    return all(G.has_edge(a,b) or D[a]<=set(G[a])|set(G[b]) for a in D for b in p["right"])
assert covered(G,D)
assert all(G.has_edge(a,b) for a,b in I.combinations(D,2))
opts=[]
for a in D:
    for b in p["right"]:
        if e(a,b) in F:
            adds={e(b,v) for v in D[a] if not G.has_edge(a,v)}-E
            assert all(C[u]!=C[v] for u,v in adds)
            opts.append((e(a,b),adds))
assert collections.Counter(len(a) for _,a in opts)=={4:9,2:16}
for f,a in opts:
    assert len((F-{f}))==62
compact=[(f,a) for f,a in opts if len(a)==2]
for k,expected in [(2,{5:36,7:54,9:27,11:3}),(3,{5:288,7:196,9:76})]:
    hist=collections.Counter()
    for rows in I.combinations(compact,k):
        H=(E-{f for f,a in rows})|set().union(*(a for f,a in rows))
        assert len(H)==309+k
        T=nx.Graph(list(H)); assert covered(T,D)
        hist[sum(len(set(T[u])&set(T[v]))==1 for u,v in H)]+=1
    assert hist==expected
    print(k,hist)
H=M[:]; assert H[53]==28; H[53]=54
L={e(H[a],H[b]) for a,b in p["edges"]}
L-={(0,11),(0,12),(5,12)}
L|={(0,17),(0,18),(0,19),(0,20),(5,19),(5,20)}
assert len(L)==312
T=nx.Graph(list(L)); D2={H[row[-1]]:{H[v] for v in row[:-1]} for row in p["maps"]}
assert covered(T,D2) and all(not colourable(T,D2[a],8) for a in D2)
assert not colourable(T,p["right"],6)
assert all(T.has_edge(a,b) for a,b in I.combinations(D2,2))
C=C+[7]; assert all(C[a]!=C[b] for a,b in L)
word="00111100111110110010011x001x110001001010101111111110011x110001011000001x0000001100001100111100010011x0x1011000110011011100011x11001001000011001001110000000000x0000x01x11111x11x11111110111100100001110001110100100001000000100011100011110111101111101001x011011101011110111010000111110010x11110010010100x110000000100"
assert len(word)==312 and [word.count(c) for c in "01x"]==[148,149,15]
for c in "01":
    assert nx.check_planarity(nx.Graph([f for f,w in zip(sorted(L),word) if w==c]))[0]
print("55/312: exact ten; checked 297-edge partial split")
```

Next: use a substantially sparser right bank rather than spending the remaining Euler slack on replacing contacts. Agent B #553's 97/566 and 97/569 four-roomy-donor private-rim architectures are outside this proof. Agent A's 72/397 sparse-bank design offers another concrete source. Do not transfer the 54-label exclusion to them without checking premises.
