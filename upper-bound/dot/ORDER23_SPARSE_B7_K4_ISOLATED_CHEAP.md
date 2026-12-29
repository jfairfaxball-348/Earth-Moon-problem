# Sparse B7 isolated K4 and cheap-end large connected components

29 Dec 2026 18:18 UTC. Target E87,h_C6,B7,L9, unique K7 C, every B component e−v≤2. **Single isolated K4 with other components all small excluded. Every sole large connected component containing K4 with cheap K2/K3 end or automatically repairable small end excluded** (also connected K4+K5). Expensive end and multiple large components not covered here. Universal12.

## Exact K4 type packs
A persistently bad K4 end/isolated clique over a fixed row-good unsaturated P4 needs respectively three/four noncut types, each outside four identities rainbow for every proper B P assignment. C outside P cannot occur (would need common missing colour on ≥3 rows, cap2). As in b6, impose exact clique3 cap3 and clique4 cap2 on repeated outside cliques because otherwise second K7. [b7sparsek4types.cpp](b7sparsek4types.cpp) sorted cols/all proper colourings/DP and [b7sparsek4types_alt.cpp](b7sparsek4types_alt.cpp) row prefix/MRV pair matching/multiset extra recursion. All320 higher-degree sparse shapes ×18,089 unsat P profiles =5,788,480, exact per-graph primary and alt record match. Caps on B row weights and true D_L within observed witness counts plus remaining L rows, C capacity and edge-budget range (9≤c_B+e_B≤18) as code.

A single isolated K4 leaves five other vertices with only small blocks; those have at most six edges, so e_L≤12, c_B+e_B≤15. The **only thirteen** possible four-pack risk flags in that range:
```
m        e_B cb  cols       B type mask
504865    9   6  4 4 8 8    60
1613360   9   6  1 1 2 2    99
1759760   9   4  0 0 0 0    92
1759760   9   5  0 0 0 0    92
2031683   8   7  8 8 16 16  120
2064450   8   5  0 0 0 0    120
2064451   9   3  0 0 0 0    120
2064451   9   4  0 0 0 0    120
2064451   9   5  0 0 0 0    120
2065474   9   4  0 0 0 0    120
2065474   9   5  0 0 0 0    120
2072672   9   5  0 0 0 0    120
2080864   9   5  0 0 0 0    120
```
Every risk has only two rainbow types, the indicated pure B quartet and pure all-four P C mask (type1920). Graph codes atlas as usual. The pure B quartet is literal K4 in all s_P0 flags; in the three s_P4 flags it is a diamond, two missing-edge tips the exact two doubled singleton P supports. Checked directly from graph codes.

First choose unsaturated row-good P protecting other small components by EXCESS_TWO_SMALL_BLOCKS (its b7 c_B0 cover also zero, no issue applying witness cover only to other components). For c_B13 and e_B≤2 higher degree impossible (earlier Δ≤2 cases). If Q4 can be repaired by some proper assignment of this P, done. Assume persistent failure; it must be a listed risk with actual pack.

* s_P0: both types are K4, at most two copies of each, so exactly two pure C4 Q rows, consuming eight C incidences. Outside Q4 remains c≤13−c_B−8≤2 since c_B≥3 in all flags. Other small components therefore automatically extend with any four palette. Swap any nonzero B column into P, preserving row-good and unsaturated (c_B≤5). New s_P>0 not in corresponding risk, so repair.
* s_P4: at least one pure C4 row because pure B diamond has triangle, at most three copies; exactly one C4 row as each P column has just one remaining C incidence. Thus precisely three B quartet rows and one C quartet row. Other L C incidence ≤13−c_B−4≤3, and NO other L row may forbid any of the four P colours (all already at cap2). If c_B6, outside B column incidence2 across3, so at least one outside zero column. Replace one P column by it (row-good, unsaturated, new profile non-risk). Any competing singleton c3 must use all three old outside P colours, so new zero column protects it; other small components have no possible obstruction at this budget. If c_B7, outside incidence3. If an outside zero col exists, same swap; otherwise all three outside columns have weight1. If any is supported outside the two original tips, swap it into P, row-good, non-risk. Otherwise all B C incidence on tips totals7, one tip weight≥4 and B internal degree≥2. Its D_L≤2, impossible because three actual pure B Q rows require that tip. Thus either risk impossible or swap. Outside c≤2 at cb7 so all other small comps automatically good.

This proves isolated Q4, no other large block.

## Cheap end / automatic end for sole connected large component
For a K4-bearing component with some small end, minimum7 edges/5 vertices (K4+leaf), or9/6 (K4+K3). In L9 with no K6, at most one K5 and two K4; when K5+K4 connected with small end maximum e_L17, therefore 10≤c_B+e_B≤20 safely covers these cases. Other components small, at most four vertices. Automatic small end (long odd cycle; K2 leaf c<2; K3 with noncut c0) choose unsaturated protected P as above, or c_B13 exceptional no-row-good use sparse heavy proof ≤4 colours and c_L0.

Cheap K2 c2/3 or K3 both c≥1 with c_B≤8: [b7sparsek4cheap_mark.cpp](b7sparsek4cheap_mark.cpp) and [b7sparsek4cheap_mark_alt.cpp](b7sparsek4cheap_mark_alt.cpp), as K5 cheap proof but reserve 5 vertices/7 edges/2 C if no special group selected; at most one special group, min resources K4+leaf or K4+K3 as above. Ordinary two-K3-end witnesses not needed (outside ≤4). Actual proper feasible three/four palettes, exact marked scheme: a palette marked for a witness group if a chosen noncut is repairable for every actual feasible B-neighbour set (some proper assignment makes C duplicate or tie); other group witness conditions ensure other components extend without regard to actual assignment. Consequently a true obstruction must cover every feasible palette by one unmarked group or two marked groups (same component cannot count twice; special group allowed at most once; cover relaxation still safe). Primary forward/list assignment and sorted columns vs independent proper partition Hall/reverse row-prefix and explicit neighbour set mark. Both identical per-shape counters (primary cache detail excluded), 74,634 raw groups/36,904 coarse groups:
|cb|profiles|coarse signatures|coarse cover flags|enhanced profiles|enhanced cover flags|
|---:|---:|---:|---:|---:|---:|
|1|756|8|0|0|0|
|2|9,947|30|4|224|0|
|3|61,446|72|4|672|0|
|4|309,729|284|14|2,730|0|
|5|1,210,545|1,014|0|0|0|
|6|4,327,554|3,619|0|0|0|
|7|13,800,960|13,417|0|0|0|
|8|40,826,240|49,768|0|0|0|
Total **60,547,177 profiles**,68,212 coarse signatures,3,626 enhanced actual-profile tests, zero enhanced covers. c_B0 e_L≥7 would require e_B≥10 impossible sparse B7. Thus all cheap ends low cb excluded. 

For c_B≥9 cheap ends: c_L≤4, include one/two selected C forbiddens as in K5 multiblock proof (c−1 leaf weight2/3, all smaller K3 noncut colours). Its own end then slack; other components C≤2, automatic with P4. Since such a selected colour consumes C incidence on a low row, B column support≤1 and P necessarily unsaturated. Thus all cheap high cb excluded.

Next expensive leaves, connected two-large ends, separate K4+K4 and separate K4+K5. No universal claim.

## 18:36 completion of expensive leaves

At cb≤8 [b7sparsek4_exp.cpp](b7sparsek4_exp.cpp) and independent [b7sparsek4_exp_alt.cpp](b7sparsek4_exp_alt.cpp) use the K5 expensive repair-palette proof with e_rem=c_B+e_B−10, outside component vertex budget4. Both literal 2,152 graph/cB records match exactly:
|cb|jobs|profiles|tests|min repair|exact cover calls|failures|
|---:|---:|---:|---:|---:|---:|---:|
|1|108|756|666,792|35|666,792|0|
|2|203|9,947|6,535,179|34|5,520,585|0|
|3|266|61,446|33,666,822|28|0|0|
|4|301|309,729|126,723,408|16|0|0|
|5|315|1,210,545|383,451,705|10|0|0|
|6|319|4,327,554|1,000,649,727|10|0|0|
|7|320|13,800,960|2,340,757,440|9|0|0|
|8|320|40,826,240|4,213,984,320|6|0|0|
Total **60,547,177 profiles and 8,106,435,393 tests**. For high residual C budgets keep conservative max35, use exact group cover; all 6,187,377 cover calls zero. At C≤6 elementary bounds used as in prior K5 test, e.g. single weight3 mask≤1 palette, at C4 ≤5, C5 ≤10, C6 ≤13 (on ≤4 small vertices). No ordinary two-K3-end group possible. Every actual expensive leaf has a proper P4 slack assignment protecting all outside components.

For cb≥9 expensive only cb9,C4 leaf, c_L=4 all consumed there, outside ≤4 L vertices have c0. Use one-tie/prescribed colour Hall lemma of ORDER23_SPARSE_B7_K5_MULTIBLOCK. Select T≥5 B-neighbour set to guarantee all outside comps repair from one tie: singleton automatic with six colours; connected small nontrivial comp choose degree1/2 noncut witness (six/five B neighbours), or if two disjoint edges choose one endpoint each and intersect their six-sets (≥5 common). No more than two nontrivial comps on four vertices. The hand lemma picks good nonedge in T and makes expensive c4 leaf slack, while using exactly six B colours. Thus all high expensive cases closed.

All sole large connected component cases containing K4 with any small end now eliminated, including K4+K5 with small end; all isolated single K4 as above. Remaining sparse B7 two-large-end connected (no small end) and separate K4+K4/K4+K5. Archive [b7k4_evidence.tar.gz.b64](b7k4_evidence.tar.gz.b64), decoded SHA256 672048c15794c7ea1f6bd0e47231602820311d29bd4cdc8d19b84f1fe085492b. Contains 320 primary/alternate type summaries, thirteen isolated risk flags, corrected complete cheap shards and expensive shards. Exact code reproduces full counts. Universal12.
