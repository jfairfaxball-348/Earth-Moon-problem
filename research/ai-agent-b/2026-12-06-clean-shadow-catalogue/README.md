# No clean shadow tile survives: the binary mixed-Hajós family is closed

**Theorem.** A binary Hajós assembly of at least two leaves, each
a copy of (K_9) or (K_6ee C_5), cannot yield a biplanar
selective shadow lift. In this lift, disjoint independent sets of
old vertices may each share a shadow, and an apex is adjacent to
every shadow and exactly the unselected old vertices. The theorem
covers arbitrary binary assembly shapes and permits deletion of a
generated cross edge at a later join. It does not cover other leaf
graphs, later arbitrary edge deletion, or other lifting rules.

## Clean leaf reduction

Call an original leaf **clean** if exactly one of its original
edges is deleted. Each leaf loses at least one original edge at
its first join. With (L) leaves, the joins delete at most
(2(L-1)) original edges in total. Thus at least two leaves are
clean. It suffices to exclude each possible clean tile as a
subgraph, without making any claim about how their embeddings glue.

The [local profile proof](../2026-12-06-shadow-join-overlap/README.md)
shows that a clean (K_9) leaf must contain one of four specific
local shadow tiles. It uses the
[nonbiplanarity of (K_9)](https://doi.org/10.1090/S0002-9904-1962-10850-7):
every old (K_8) must have at least two selected vertices, since
a sole selected vertex can be replaced by its shadow before
adding the apex.

A clean (K_6ee C_5) leaf has 11 old vertices and 49 retained
old edges, so its bare cone is saturated. A local independent
group (S) costs (|N(S)|-|S|-5) of its Euler deficit. After
one edge deletion, this quantity is nonnegative for every
independent set. For the three deleted-edge orbits the standalone
checker finds:

| Deleted edge | Independent groups | Zero-cost groups | Retained old (K_8) cliques |
| --- | ---: | ---: | ---: |
| Universal–universal | 17 | 0 | 0 |
| Universal–rim | 17 | 0 | 3 |
| Rim–rim | 18 | 1 | 4 |

The one neutral group is the independent triple of the remaining
rim path. When an old (K_8) remains, it contains at most one
selected vertex, even if that triple is used. Those two deletion
orbits are therefore impossible. In the remaining orbit there
are no shadows, and the cone is (K_5eeoverline{K_2}ee C_5),
which is exactly **tile A** below.

## Excluding the four tiles

| Tile | Vertices | Edges | Geometry proof |
| --- | ---: | ---: | --- |
| A: two common vertices selected | 12 | 60 | Externally checked DRAT |
| B: one common and separate endpoint shadows | 13 | 66 | Externally checked DRAT |
| C: one common and one shared endpoint shadow | 12 | 58 | Complete maximal-page census; two distinct planarity implementations |
| D: two common and one shared endpoint shadow | 13 | 66 | Externally checked DRAT |

A, B and D are saturated. In any biplanar split, each page is a
triangulation with exactly two faces at every page edge. The
ordinary CNFs use two separate face indicators per eligible
triangle, one per page. They require both incident faces, enforce
the exact page edge budget, and use only verified graph
automorphisms for lexicographic symmetry. A lexicographically
largest page-edge vector over vertex automorphisms and page
exchange exists, so the symmetry restrictions preserve at least
one split whenever one exists. No dynamic nonplanarity cuts are
needed. The independent formula digests and external replay
results are in `saturated-replays.json`.

### Exact census for C

Tile C is (K_6) joined to a five-cycle with one duplicated rim
vertex. A biplanar split of its 58 edges has a page with at least
29 edges. Augment that page to a plane triangulation (T) on
the same 12 vertices. At most one edge of (T) is absent from
the tile. Now (Gcap T) is planar, and (G-T) is a subgraph
of the other original plane page. It is therefore enough to
test the complement page for every such (T) and labeling.

[plantri 5.8](https://users.cecs.anu.edu.au/~bdm/plantri/) lists
all 7,595 unlabeled 12-vertex triangulations. For each, choose
the six nonuniversal labels in all 924 ways, and map the tile's
missing-edge pattern onto them. There are 180 different labelled
missing patterns on those six labels. Keep only those having
at most one edge in (T). Before checking each such complement,
test its common subgraph obtained by deleting every edge
between the six nonuniversal labels. If the common subgraph is
nonplanar, every candidate complement is nonplanar. If different
missing patterns give the same remaining complement edges, a
single check suffices.

The two exact runs had the same counts: 7,017,780 candidate
six-label sets; 3,491,251 with at least one allowed pattern;
3,375 with planar common subgraph; and **297,373 final complement
checks, none planar**. One run used the included Left–Right
kernel, the other used the Boyer implementation distributed with
[planarity 1.0.0](https://pypi.org/project/planarity/1.0.0/).
Both started from the same complete catalogue; independence here
means different algorithms for the planarity decisions.

## Replay

```sh
python3 verify_sulanke.py
# These three ordinary-CNF replays need python-sat and drat-trim:
python verify_AD.py --drat /path/to/drat-trim --out ./proofs
# The catalogue replay needs gcc, g++, curl, tar, and sha256sum:
bash replay_tile_c.sh ./tile-c-replay
```

To reproduce the second catalogue run, extract the planarity
1.0.0 source distribution and set `PLANARITY_C_SOURCE` to the
absolute path of its `planarity/c/graphLib` directory before running
the last command. The source distribution SHA-256 is
`9129d2429fc54c70a976cdf59b21a9c6a542466cf49747c1bbce1f27d59f4f3e`.
The catalogue's two checksums and recorded counts are part of
the replay.
