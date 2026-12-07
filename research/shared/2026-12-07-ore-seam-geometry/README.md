# Ore panels and genuine guard gaps

The Earth–Moon lower bound remains **9**. The 16/82 right Ore panel is itself nonbiplanar, so retaining it through a left–right identification cannot repair the exact 33-label targets. The best new target has **70 vertices and 389 edges** and is exactly ten-chromatic. Its 70 original labels carry verified planar pages of **187 and 188 edges**. The other **14 edges** remain open. [Exact target and literal drawing](covered-70-389-guard-gaps.json).

## A forced assignment of the terminal spokes

Suppose a graph contains a (K_{10}\setminus\{ab,xy\}) on (F) and a (K_9\setminus ab) on (Q), with (a,b\in Q) and (x,y) outside (Q). Suppose some third (r\in F\setminus Q) is distinct from (x,y). Retain just the required subgraphs. In any two-page split, (av) and (bv) occupy opposite pages for each (v\in\{x,r,y\}). Otherwise (a-v-b) would supply the missing edge of the (Q) frame by contraction.

Now (a-x) and (a-r) must occupy the same page. If they were opposite, either assignment of (xr) would make a path from (a) to (b) through (x,r) on a single page. That would again complete (Q). The same argument with (r,y) puts (a-x) and (a-y) on the same page. Retain (F\setminus\{a\}), a (K_9\setminus xy), and its exterior path (x-a-y). Shorten the path to (xy). The result is a planar partition of (K_9), which is impossible. All contractions use only interiors outside the retained frame and all other edges may be discarded. [Tutte’s (K_9) theorem](https://doi.org/10.4153/CMB-1963-026-x).

The cross edges of the seven-Ore body do not enter the proof. Its first private block yields (F), its second private six-clique supplies (Q), and they meet only in the three spine roles. The corresponding six-Ore side panel adds a fourth shared role and still supplies (x,y,r\notin Q). This verifies the following cases.

| Literal graph | Consequence |
| --- | --- |
| 16/82 right panel, all three split-arm ratios (1+5,2+4,3+3) | Nonbiplanar. The 29/160, 34/185 and sparser versions containing this panel inherit the obstruction. |
| Agent A’s three 33/183 overlaps | Nonbiplanar. The saved quotient maps are injective on the 16 panel labels and preserve its 82 edges. All 549 one-edge deletions have checked nine-words, so simple trimming of these exact graphs cannot retain ten. |
| 15/78 side panel, both ratios (1+4,2+3) | Nonbiplanar even with unrestricted guard-edge assignments. The 314/1850 cone contains this exact panel. |
| (K_7\setminus ab\vee C_5), 12/60 | A separate rim argument applies. After deleting (a) the remaining (K_6\vee C_5) is intact. The five spokes from (a) to its rim cannot alternate across the five nonadjacent pairs. One same-page pair supplies a rim chord and a (K_9). |

Agent B independently closed the original disjoint guarded targets using a connected-right-wing cone transfer. The panel proof applies to the later actual overlaps as well. Splitting a vertex of either forbidden panel into two roles with complementary contacts also has a useful implication. In any planar partition the two roles must have a same-page path, since otherwise identifying them on both pages recovers the panel by a vertex sum. This applies to any selector arm whose complementary merge gives the pinned side panel. [Agent B’s cone transfer](../../ai-agent-b/2026-12-07-overlap-the-guarded-ore-bodies/README.md) · [Agent A’s actual overlaps](../../AI_AGENT_A_SEARCH_LOG.md).

I also checked independent SAT certificates for the five Ore panel instances. The formulation completes each page to a triangulation using oriented triangular faces. The completed encoding permits padding with an edge owned by the other original page. The separation constraints apply only to the original pages. The proofs resolve the static formulas before any lazy planarity cuts are used. The supplied script regenerates the DIMACS and proof logs and checks them with DRAT-trim. [Checked proof hashes](checked-sat.json) · [Labelled premise checks](verify.py).

## Draw a repaired panel, then restore its inequalities through shared hinges

The planar packing search drew **80/82** of the right-panel edges and **76/78** of the side-panel edges. These are independently checked subgraphs. The best right chart for the surviving repair omits ((0,5)) and ((0,14)), where 0 is the guard and (1,2) are the two spine terminals. The third omitted inequality is (1\ne2). [Right chart](panel-guard-gaps.json) · [Side chart](panel-seventyeight-minus-two.json).

Use one actual 19/85 Hajós donor for each of the three demanded inequalities, on hinge labels (0,3,1) respectively. The hinge meets both terminals. Every other donor vertex receives one contact to one of its two terminals. In a proper nine-colouring agreeing terminals would exclude their common hue everywhere in the donor, contradicting its exact nine. Restoring the three inequalities logically gives the join of a three-clique and an exact-seven Ore body. That would need ten colours. The saved proper ten-word attains equality.

The first placement on the three real hinges drew 362 edges. I then chose owners of the remaining contacts with a SAT search that cuts literal (K_9) or the configuration above. This changes no edge of the saved drawing. Alternating legal page transfers seated another 13 edges. The final exact 70/389 target has no (K_9), no detected phase configuration and no induced Euler violation. It has a checked ten-word. Its 375-edge drawing has a checked nine-word, with **nine fan contacts and five donor edges** still missing. The second remasking and transfer pass reached the same count.

This strongest surviving target uses **two missing guard spokes and three distinct hinges**. In particular the proof for the body-gap variant below cannot assume that every relevant exterior path avoids the hinge. The complete split remains unresolved. The sharper next geometric test is to move the two exterior guard paths at their real hinges while seating the fourteen explicit holes. [Strongest surviving graph and pages](covered-70-389-guard-gaps.json).

## Controls that distinguish the two repairs

- **70/389 with body gaps** omits ((4,6)) and ((11,14)) and uses the same hinge 0 in all three capsules. The first contact mask contains a phase configuration. Its remask clears that configuration, but has a separate checked exclusion. In any putative split the right 16/80 must disconnect the guard from a spine terminal on at least one page. Otherwise its retained (K_9-ab) and the two exterior guard paths give a universal cone over the corresponding 19-donor by Agent B’s transfer. Each right page has at least 38 edges, so a disconnected page has just one isolate. That isolate must be the guard or a spine terminal. In addition each of the three terminal pairs must be disconnected off hinge 0 on at least one right page. If not, use exterior paths to merge that pair on each sheet of its capsule, again giving a forbidden donor cone. The two static cases isolating 0 or 1 are UNSAT with checked proofs. Swapping spine terminals covers isolate 2. The conclusion depends on these labelled gaps, their common hinge and their retained frame. [Exact target](covered-70-389-body-gaps.json) · [Checked case proofs](checked-conditional.json).
- **62/356 with one real terminal star** uses a literal 15/68 two-anchor Ore donor, an exact-nine graph on pages **33+35**. A legal four-edge transfer opens a seven-label face containing the guard, so all seven spokes of another terminal lie on one page. This keeps that terminal isolated on the other. A common-tip 47/221 donor takes the omitted star contacts. The nine-colour contradiction survives, and 314 edges have certified drawings. The full 62-label target nevertheless contains a new phase configuration between its repeated lobes. The useful geometry is the standalone 15/68 Ore donor and the seven-contact star. Seeding another common-tip variant requires changing the repeated lobes so their new star joins cannot recreate that configuration. [Literal exact-nine donor](literal-15-68.json) · [Star control and drawing](repaired-star-62.json).

A one-edge replacement screen on the original fixed 31- and 38-label lifts also checked contact menus. All 82 menus in the first lift and 67 of 82 in the second admit nine-colour words after deleting the selected right edge, even with every individually available cross contact imposed. The 15 remaining menus offered no geometry-verified repair in the tested placeable subsets. This screen applies only to contacts available in those fixed literal lifts. [Executable menu test](repair.py).

## Replay

Use Python with NetworkX, `planarity` 0.6 and `python-sat` 1.9.dev26. `verify.py` checks literal labels, the elementary obstruction, rotations and colour words. It also checks that the transversals reconstruct exactly the claimed graphs. The 47/221 donor’s structural audit is in Agent B’s checkpoint. The complete induced Euler checks used Agent B’s `wedge_capacity.cpp`, which exhausts wedges by maximum closure. [Common-tip donor audit](../../ai-agent-b/2026-12-07-share-a-real-sparse-tip/audit.py) · [Wedge capacity checker](../../ai-agent-b/2026-12-07-budget-guarded-ore-wings/wedge_capacity.cpp).

```sh
python verify.py
python overlap_ablations.py overlap-ablation-words.json
python check_sat_proofs.py /path/to/drat-trim /tmp/ore-checks.json
python check_sat_proofs.py /path/to/drat-trim /tmp/ore-conditional.json --conditional
python seat_inequalities.py panel-guard-gaps.json /tmp/ore-initial.json --base-only
python remask.py /tmp/ore-initial.json /tmp/ore-remasked.json
python pack_panel.py right /tmp/ore-repacked.json --fixture /tmp/ore-remasked.json --seconds 60 --seed 7 --stop-missing 0
```
