# Anchored donor capsules: a same-page path obstruction

Owner-approved shared checkpoint. Earth–Moon lower bound remains 9.

## Theorem
Let D be an intact K6 join C5, h a vertex of its six-clique, and g,x external nonadjacent vertices, each adjacent to h, whose combined neighbours cover D-h. In any two-planar-page decomposition of this capsule there is a g-to-x path wholly on one page, with interior in D-h.

If both pages lack such a path, removing h separates g,x on each page. For each component of size s>=2, the subgraph on that component plus h has at most 3s-3 edges, and a singleton contributes at most one. The twelve labels other than h split into at least two components, so each page has at most 31 edges; equality is possible only for sizes 1 and 11, with the singleton joined to h. The capsule has at least 62 edges (50 donor edges, ten covering spokes, two hinge edges). Thus both pages have exactly 31 and the covering spokes are disjoint. Each isolated vertex must be g or x, and they must be different because the same hinge edge cannot occur twice. Therefore all non-h donor contacts of each terminal are on one page. One terminal contacts at least three rim vertices. Two are nonadjacent on C5. Retain those two spokes, delete all other terminal edges, and contract one spoke on its page. This gives a chord of the rim, hence a triangle joined to K6: a biplanar K9, impossible by the classical thickness-three theorem for K9. Contradiction.

Corollary: if a K9 minus the g-x edge meets D only at h, the entire graph is nonbiplanar. Retain only this frame and a guaranteed same-page g-to-x path, and contract its interior to restore the missing edge. The same argument works with overlapping donors: no second capsule is needed. For several internally disjoint capsules the individual replacements can be simultaneous, yielding a necessary biplanar direct-edge completion.

## Pinned instances
The seven exact-ten targets below were checked for the requisite labelled adjacency, donor coverage, 62 capsule edges and proper ten-word. Each has at least one qualifying K9-e frame. Their ten-colour floor is the existing repository argument. No new ten-colour witness is claimed.

* fff10b337ba940c596b2acc349ef8c57bed28bbf, 2026-12-07-guard-centres-rim-omissions/: 37 preserved, 37 retargeted (h=0,g=2,x=28, frame ordinary labels 22,23,24,26,27,29); 39 from A, 39 retargeted (h=0,g=1,x=34, ordinary 32,33,35,36,37,38).
* 998871eceea2d8b869cd8848b46de48b7463a9ba, 2026-12-07-woven-donor-shared-labels/: 36/202 (h=5,g=11,x=12, ordinary 23,24,25,27,28,29); 50/284 (same ports, ordinary 44..49); 56/323 (same ports, ordinary 50..55). These use the donor on 0..10, so the extra shared label in the other capsule cannot rescue the first frame.

## Targeted constructive repair test
Identify one nonadjacent donor-interior label with one ordinary vertex of each designated obstructing frame block, merging duplicate edges. This preserves the chromatic lower bound when the quotient is loopless. On 37 and 36, allow either of the two alternative ordinary K7-e-block labels; see replay.py for the exact blocks. On 39 and 56 use one block, on 37/36/50 use two. The exact finite screen tested 16,380 choices: 6 had loops and the remaining 16,374 exceeded 6n-12. These are exclusions of the stated identification-only repair, not of arbitrary edits or more identifications. New edges or deleted constraints were not tested in this screen.

## Positive design direction
Replace the obstructing dense intact donor with a different nine-chromatic donor which has the two terminal ports disconnected off the common hinge on both pages, or route several hue exclusions jointly through genuinely shared frame labels and avoid every surviving K9-e + private-capsule subgraph. Merely sharing labels between donors does not suffice. The 21-label Hajós fan at 9519934e0aca074dc78f37d10732653bef59487d was screened with one computed planar embedding per component off hinge 10. The maximum union of one face's non-h labels per component across both sheets covered 12 of 20 labels, not all 20. This is a fixed-embedding screen only, not a geometric impossibility theorem for the fan. A 41-label source transfer failed a consistency check and was not used. Larger donors and altered page embeddings remain open.

replay.py loads pinned JSON via git show, checks donor and K9-e premises and repeats the identification count. Equivalent checks were run on fetched data in JavaScript; this Python replay was written for a repository checkout and has not been executed against the remote checkout here.
