# Vacancy reachability components and layer-blocked edges

30 Dec 2026, 03:21 UTC. New all-order criticality-dependent geometry extending [KEMPE_MIXED_CUT_ROOT.md](KEMPE_MIXED_CUT_ROOT.md), but uses all proper one-vacancy states rather than a fixed coloring or fixed initial move component. No order assumption, no BK used. Does not yet resolve the connected reachable case.

## 1. Global movable edge graph

G hypothetical minimum-order non-11-colorable biplanar, edge-maximal at that order, so complete its two layer drawings to triangulations (added union edges already in G, potentially shared). Define edge uv of G **movable** if in some proper 11-coloring of G−u, the color on v occurs exactly once among N_G(u). Such a coloring exists for each vacancy by criticality. Shift vacancy u→v (give u the old color of v, uncolor v); proper. Since color of v was proper before, the color now on u occurs uniquely among N(v), so reverse move legal. Thus movable symmetric. We allow all colorings of each vacancy in this definition; connected components R of movable-edge graph are global position components (do not assert all actual state sequences connect without free recoloring at a vacancy).

Every vertex degree11 has ALL edges movable (root sees rainbow eleven), so no such vertex has edges to other components. Every vertex in every vacancy coloring sees all eleven labels (else fill). For v with degree d=11+e, at most 2e neighbors have repeated colors, in ANY vacancy coloring, because each repeated color class of size s consumes s−1≤e surplus and s≤2(s−1). Hence universally nonmovable neighbors, including all neighbors outside its movable component, number ≤2(d−11).

## 2. Layer face repair bounds

In a completed layer, all neighbors of v in that layer are cofacial after deleting v. Any selected three can be made a clique within that layer after deletion (draw triangle inside exposed face), and any two can be joined by edge. Existing edges assigned to other layer need not duplicate. By minimality any such augmented G−v remains 11-colorable.

All globally nonmovable neighbors must carry repeated colors in every proper G−v coloring. The number of repeated COLOR CLASSES at v is at most e=d−11. Therefore:
- If d(v)=12 (e=1), at most ONE nonmovable neighbor in either layer: two on one layer can be joined in that exposed face, forcing distinct repeated colors, impossible.
- If d(v)=13 (e=2), at most TWO nonmovable neighbors in either layer: three can be made triangle forcing three distinct repeated colors. 
- In general any set of blocked neighbors that can be made clique of size e+1 within the two exposed faces gives a contradiction; not necessarily all same layer. We only use elementary same-layer sizes two,three here.

These statements cover edges shared by layers too: siblings in ANY one layer suffice.

## 3. Cross-component edges must meet degree ≥14 if incident original low

Let R,S be different movable components, uv a cross edge in one completed layer T. Suppose d(u)≤12. It must in fact be 12 (d11 no cross). At u, uv is the UNIQUE cross edge on that layer. The two facial triangles incident uv have distinct third vertices w1,w2 (n≥4); uw_i are T edges. Both w_i must belong to R (else u another cross edge). Consequently v has three distinct cross neighbors u,w1,w2 on T, impossible at d(v)≤13 by layer bounds. Hence

    every edge between different movable components with a low (degree11/12) endpoint has OTHER endpoint of degree ≥14.

In particular every connected component of the original low-induced graph lies wholly in ONE movable component, not just original degree11 adjacency. Original degree13 vertices cannot meet a low vertex across different movable components. This is a genuine all-order geometric restriction using critical colorings; it does not hold from average degrees alone.

## 4. Four-high K4 (or clique high cut) implication

In critical G, removing a clique cannot disconnect G into two nonempty shores: color each proper shore plus clique with 11 and permute clique colors consistently; combine. If original high graph is a clique (e.g. exactly four mutually adjacent highs), the low-induced graph is connected. Thus ALL original lows lie in one movable component R. Any outside high v has all its low neighbors blocked, and at most |H_high|−1 high neighbors. Hence

    d(v)−(|H_high|−1) <= 2(d(v)−11),
    d(v) >= 23−|H_high|.

For exactly four highs any high outside R must have original degree >=19. In particular if all four have degree≤18, R=V(G), independently of graph order. This is not a coloring proof (global position reachability is weaker than a connected actual single-coloring-state graph), but it sharply separates very-high hubs from the low reachable region. More generally all degree13 high vertices adjacent to a low automatically lie in its R by §3.

## Next

Use universal blocked-neighbor layer capacity at high boundary to charge cross-component incidence to high excess and Euler defect; or exploit a single global movable component by tracking actual state-component size/count and singleton-color classes. The linked Kempe-path constraints apply in each vacancy state. No assertion that global reachability itself implies a repair.
