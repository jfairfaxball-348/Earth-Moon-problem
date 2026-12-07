# Mission 011 — independent-gadget obstruction and a shared-core repair

7 December 2026. Continuation of Agent C Mission 010 (6bb8fdbf67614f1133cfd7b8eff0adb79ded1a0a).
No certified ten-chromatic biplanar graph; 9 <= chi_2 <= 12 remains unchanged.

## Theorem: independent inequality gadgets reduce to apex witnesses

Let F be a nonbiplanar simple graph. Replace some of its edges ab by gadgets with private donor D_ab, whose vertices each see at least one of a,b. Assume the donor vertex sets are pairwise disjoint and disjoint from the frame. Each donor is at least nine-chromatic. If the resulting graph has a two-planar-layer partition, then at least one cone K1 join D_ab is itself biplanar and hence at least ten-chromatic.

Proof. Restrict each page to the gadget (D_ab and its two terminals, retaining donor and attachment edges). If neither page has a terminal-terminal path, identify a,b in each page. This identifies vertices of distinct connected components and preserves planarity. The union after duplicate removal is precisely the cone over D_ab (extra edges may be deleted). If instead at least one page has a terminal-terminal path, contract its interior to restore ab in that page, and delete its interior from the other page. Keep the distinct frame endpoints. This is a planar minor operation in one page and vertex deletion in the other; no other frame edge is lost. If every gadget had such a path, repeat the operations on the disjoint private interiors to recover a biplanar F, contradiction. QED.

For a matching of t missing pairs in K10, at least two gadgets must lack paths in both pages, since filling t-1 gaps already produces K10-e containing K9, which has thickness 3. More generally each such blocked gadget must have m_D <= 5 n_D - 6 (Euler bound for its cone). The Sulanke donor K6 join C5 has n=11,m=50, cone 12/61 > 60. Agent B's K8-free donor has n=20,m=98, cone 21/118 >114. Thus every independent matching-frame construction of Mission 010 using these donors (even mixed, any attachment assignment, t=1..5) is NOT BIPLANAR. This includes the 43/225, 54/285, 65/345 and 70/396 cases. The proof does not require the previous solver to terminate. It does not exclude arbitrary donors, genuine overlaps, or physical lifts.

## Overlap repair

Use K10 minus (0,5),(1,6),(2,7), with one Sulanke donor per missing pair. Identify a single K6 vertex across all three donors (label 10). Each donor is still nine-chromatic; the repeated colour on a missing frame pair would leave its donor at most eight colours. Thus the overlap preserves the ten lower bound. Explicit ten-colouring below. This graph is 41/225 (Euler slack 9).

If any two gadgets have vertex-disjoint private interiors of their respective same-page paths, both gaps can be filled, producing a frame containing K9. Since each full donor cone violates Euler, every gadget has a same-page path in any successful split. Consequently ALL terminal-terminal paths within each gadget in either page must pass label 10: a path avoiding label 10 would be disjoint from a path in another gadget. This is a necessary constraint, not a sufficient condition.

In the analogous construction sharing a C5 vertex, deletion of that shared vertex leaves K8 inside each donor. The cone over the remaining donor therefore contains K9, so each gadget must have a path avoiding the shared vertex. Two such paths are disjoint; this whole shared-cycle variant is NOT BIPLANAR for any attachments covering the donor.

A bounded Boost Boyer-Myrvold planarity-guided randomized search (Kuratowski conflict edge eviction, repacking, annealing) gave:
- 41/225 common core, unrestricted seeds 71,72 (12 s each): deficits 7,5; restart from seed72, seeds74,75 (12 s each): deficits 3,5. Best 112+110=222 edges; uncovered (4,9),(31,35),(35,37). This chart has paths avoiding label 10 in rows 0 and 1 and cannot be completed just by adding missing edges.
- 41/225 common core, constraint all terminal paths through label 10, seeds81,82 (10 s each): deficits 8,10. Best 109+108=217 edges; both pages independently verified with NetworkX, and all six prohibited-path tests pass.
- 40/225 triangle-overlap (each pair of donors shares a distinct K6 vertex), seed73 (12 s): deficit 9; not closed, not prioritized.

These are bounded heuristic receipts, not optimality claims or a witness. The shared-core 41/225 graph is geometry UNKNOWN. The earlier Mission 010 "3-6 uncovered" covers several family members, not necessarily a specific run; this checkpoint supplies literal partitions for the new graph.

## Reproduce the exact graph, colour and two partial splits

Save the following Python as replay.py and run with NetworkX. Edge labels are generated explicitly in sorted order. The page word uses x for unplaced edges. The lower-bound proof is the matching argument above, with the donors explicitly K6 join C5 (6+3 colours). The two page words were verified locally using NetworkX 3.6.1.

```python
from itertools import combinations
import networkx as nx
F=set(combinations(range(10),2))-{(0,5),(1,6),(2,7)}
D=set(combinations(range(6),2))|{(a,b) for a in range(6) for b in range(6,11)}|{tuple(sorted((6+i,6+(i+1)%5))) for i in range(5)}
E=set(F)
rows=[]
for i in range(3):
    M={0:10, **{v:10+10*i+v for v in range(1,11)}}
    rows.append(set(M.values())|{i,i+5})
    E|={tuple(sorted((M[a],M[b]))) for a,b in D}
    E|={tuple(sorted((i+5 if v in {2,6} else i,M[v]))) for v in range(11)}
E=sorted(E)
assert len(E)==225 and {v for e in E for v in e}==set(range(41))
colour=list(map(int,"01234567893104562727801456272780145627878"))
assert len(colour)==41 and set(colour)==set(range(10))
assert all(colour[a]!=colour[b] for a,b in E)
words=[
("unrestricted","0110101101010110000000000011111000101101111111110001110101x000011111111100011111111000110111110000000110000000010011010011000011010111110001010100101000010001001101001110011001100101100101x001100100001111100000111011x00101101",(112,110,3)),
("path-constrained","100000011111111111001111111111111101001000000000111011010000010000110010111000100000100010001101111110011x10x100x101000110011000011001111100011101001100111010111000x1100x0001011x0001010011000000101111001001110x11x000011110011",(109,108,8))]
for name,word,counts in words:
    assert len(word)==225 and tuple(word.count(c) for c in "01x")==counts
    forbidden=[]
    for p in "01":
        G=nx.Graph()
        G.add_nodes_from(range(41))
        G.add_edges_from(e for e,c in zip(E,word) if c==p)
        assert nx.check_planarity(G)[0]
        forbidden.extend((i,p) for i,R in enumerate(rows) if nx.has_path(G.subgraph(R-{10}),i,i+5))
    if name=="path-constrained": assert not forbidden
    else: assert forbidden==[(0,"1"),(1,"1")]
    print(name,counts,"prohibited paths",forbidden,"missing",[e for e,c in zip(E,word) if c=="x"])
```

## Next target

Use the shared-core path constraint from the outset rather than repairing the unrestricted 222-edge chart. For each donor, deleting the shared core label and identifying the terminals gives K6 join C5. This offers a finite local split/signature reduction: enumerate planar donor splits with the terminal identification, unfold at the terminals, then couple the three rows and the frame through their three-boundary interfaces. Maintain the shared label literally. An overlap that is merely a duplicated physical label is not a repair. Do not revisit the disjoint matching frames with the excluded donor types.
