# Mission 010 search log (Agent C, 7 December 2026)

Start state: origin/main 08475819 (Agent B #529). Agent A's newest packets are the
19:00 UTC 135/788 target with its 27/120 donor, and the 19:03 UTC 82/474 target with
its 19/85 donor. Both are taken literally from the gzip/base64 blocks in
research/AI_AGENT_A_SEARCH_LOG.md. Tools: NetworkX 3.7, python-sat 1.8 (CaDiCaL 1.5.3)
under Windows Python 3.12. The independent DRAT checker drat_check.cpp was written for
this mission and compiled with g++ (WSL Ubuntu). It was checked on accept and reject
controls: a satisfiable formula with a bogus empty clause, a satisfiable formula with a
bogus unit lemma, and a truncated real proof are all rejected; a valid proof of a
4-clause UNSAT formula is accepted.

## 1. Donor checks

- 19/85 donor (A, 19:03): the exhaustive DSATUR search (colour_check.py) finds no
  8-colouring after 68,518 nodes, and finds a 9-colouring. Structure: Q = (K6 v C5)
  minus the edge 0-2, Hajos-joined at 0 with K9 - {0,11}, plus the edge 2-11.
- 20/98 K8-free donor (B): no 8-colouring (22,679 nodes); clique number 7; both
  supplied pages are planar.
- Sulanke K6 v C5 (11/50): exactly nine.

## 2. Row modules of Agent A's targets: exact geometry

The minor CEGAR is tools/s025_minor_cegar.py, using Kuratowski cuts plus the K9-minor
Lemma B/C clauses (--lemmaC 5). Every UNSAT verdict below was certified in three steps:
the CNF is regenerated from the recorded lemmas, and its hash must match; every clause
is re-justified (tools/s025_check_minor_cert.py); and a fresh CaDiCaL DRAT proof is
checked with drat_check.cpp.

| Module | Source | n/m | Verdict | Certified |
| --- | --- | --- | --- | --- |
| 19/85 donor + probe, omit {14,9,0} | 82/474 row 1 | 20/101 | NOT BIPLANAR | yes (18 s) |
| 19/85 donor + probe, omit {3,2,15} | 82/474 row 2 | 20/101 | NOT BIPLANAR | yes |
| 19/85 donor + probe, omit {3,2,16} | 82/474 row 16 | 20/101 | NOT BIPLANAR | yes |
| 19/85 donor + probe, omit {6,18,1} | 82/474 row 3 | 20/101 | UNKNOWN (900 s cap) | - |
| 27/120 donor + probe, omit {26,2,9,16} | 135/788 row 0 | 28/143 | NOT BIPLANAR | see receipts |
| 27/120 donor + probe, omit {18,25,4,7} | 135/788 row 1 | 28/143 | NOT BIPLANAR | yes |
| 27/120 donor + probe, omit {14,26,6,7} | 135/788 row 2 | 28/143 | NOT BIPLANAR | yes |
| 27/120 donor + probe, omit {18,20,0,1} | 135/788 row 3 | 28/143 | NOT BIPLANAR | yes |
| 27/120 donor + probe, omit {18,9,7,22} | 135/788 row 16 | 28/143 | NOT BIPLANAR | yes |

Each module was rebuilt from the packet and checked to map injectively into its target
using the row's own literal label map. Consequently **Agent A's 82/474 and 135/788
exact-ten targets are not biplanar**: each contains a certified nonbiplanar row. Their
physical lifts and chromatic certificates remain valid. A native 28/143 chart cannot
be completed for any of the five omission patterns used there. This is a closure of
those labelled modules, not of every probe placement on these donors.

Diagnosis: in every one of these patterns the probe misses exactly one vertex of a
lobe K8. Single-gap K9 completion then applies. If p sees seven vertices of a K8 Q and
misses only y, then no page contains a p-y path whose interior avoids Q; otherwise,
contracting that path in its page and deleting its interior in the other page leaves
two planar pages covering K9.

Further 19/85 probe placements (annealing for positives, minor CEGAR for negatives):

- Q + probe missing at most one Q vertex (12/59-60): annealing stalls at 1 uncovered
  edge for every tested choice. Agent A's two-omission root plates (12/58) are native.
- Lobe K9-e + probe missing {12,13} or {12,13,0}: biplanar (found).
- Whole row with omit {12,13,0}: NOT BIPLANAR (20/101). With omit {12,13,0,1}: NOT
  BIPLANAR (20/100). Both certified (certificates/D19-probe-12-13-0*). All other tested
  {12,13,x} placements stall at 2 uncovered (UNKNOWN, not excluded).

## 3. Sulanke gadget modules

K6 v C5 + probe adjacent to everything except X (K6 = 0..5, C5 = 6..10):

| X | n/m | Result |
| --- | --- | --- |
| {k0,c0} | 12/59 | biplanar (found) |
| {k0,c0,c1}, {k0,k1,c0}, {k0,c0,c2,c4}, {k0,k1,c0,c1}, {k0,k1,c0,c2} | 12/57-58 | biplanar (found) |
| {k0}, {k0,k1}, {k0,k1,k2}, {c0,c1,c2} | 12/58-60 | annealing stalls at 1 |

So X needs at least one K6 vertex and at least one C5 vertex.

## 4. Two-probe K8 frames with Sulanke gadgets

Construction (frame_targets.build): R = K8 on 0..7, probes 8 and 9 adjacent, probe i
adjacent to R minus miss_i, a Sulanke K6 v C5 donor per probe, the probe adjacent to the
donor minus X_i, and every X_i vertex adjacent to every miss_i vertex. Lower bound: in a
nine-word R takes eight hues and the two probes have distinct hues, so some probe hue c
is used on R, necessarily on a missed vertex y. The donor needs c, which can only sit on
X (the rest sees the probe), but X sees y. So chi >= 10, and a 10-colouring is found.

| Target | n/m | X per donor | miss | Verdict |
| --- | --- | --- | --- | --- |
| u_kc_m1 | 32/165 | {k0,c0} | {0}, {1} | NOT BIPLANAR, certified |
| u_kc_m2 | 32/167 | {k0,c0} | {0,1}, {2,3} | NOT BIPLANAR, certified |

Both die from the K9-minor clauses alone (zero Kuratowski cuts). A selector-based
unsat core of u_kc_m1 keeps 34 Lemma C models, almost all inside one gadget.

**Why Sulanke gadgets fail (pentagram lemma).** Sulanke's graph contains five K8s,
Q_j = K6 + {c_j, c_j+1}. The C5 vertex c_j+2 sees seven vertices of Q_j and misses
only c_j. By single-gap completion, no page may contain a c_j+2 to c_j path whose
interior avoids K6 + {c_j, c_j+1}. Suppose every C5 vertex has an attachment edge to the
outside, and the outside joins those attachments in each page. Then the C5 vertices
attached in any one page must be pairwise adjacent on C5, so there are at most two per
page. That covers at most four of the five, which is a contradiction. So in some page
the gadget's attachments must be cut apart outside the gadget. Inside a dense frame
this is a severe separator condition, and it is what the K9-minor clauses detect.

## 5. Matching frames (K10 minus a matching, inequality gadgets)

Construction (frame_targets.build_matching): frame vertices 0..9 with every pair
adjacent except (i, 5+i) for i < t. Each matched pair (a, b) carries a donor D, with a
adjacent to D - X and b adjacent to X. Lower bound: a nine-word repeats a hue on the
ten frame vertices, and the only frame non-edges are the matched pairs, so some a and b
share a hue c. Every donor vertex sees a or b, so D would be 8-coloured; but D is
nine-chromatic. Hence chi >= 10. For t = 2 this is the mechanism of the earlier
36/203 family (Mission 006: two missing frame pairs, each carrying a donor that sees
one of its ends). What is new here is t >= 3, the K8-free variant below, and the
slack accounting. check_matching_premises() verifies these premises on
the literal labels, and 10-colourings were found for every target below.

Gadget contraction lemma: if an a-b path inside a gadget lies in one page, contract it
there and delete its interior in the other page. If t-1 gadgets were contractible this
way, the result would be K10 - e, which contains K9. So at least two gadgets must be
blocked in both pages. One way to block both pages is to put all a-attachments in one
page and all b-attachments in the other.

Sulanke gadgets, X = {k0,c0}: m3_kc 43/225, m4_kc 54/285 and m5_kc 65/345 (slack 21,
27 and 33). Annealing for 600 s leaves 3-6 uncovered edges. The minor CEGAR hits its
1,800 s cap, so the verdict is **UNKNOWN**: neither excluded nor split.

**K8-free variant.** For t >= 3 the frame itself has clique number 10 - t <= 7. With
Agent B's K8-free 20/98 donor (clique number 7) and X a hitting set of its fifteen K7s
(minimum size 2, e.g. {0,6} or {6,12}), every clique stays inside one gadget plus one
frame vertex. Such a clique has at most 6 + 1 vertices, so **the whole graph is
K8-free**. Single-gap completion, the mechanism behind every exclusion in sections 2-4,
then has nothing to act on. Slack is 3 + 3t, which gives 70/396 (slack 12) at t = 3.

B-gadget pieces (annealing; a positive objective at the cap is never a negative):

| Piece | n/m | Euler slack | Best uncovered |
| --- | --- | --- | --- |
| B 20/98 + a (sees D - X) + b (sees X), X in {0,6}, {6,12}, {0,6,12}, {6}, {0} | 22/118 | 2 | 4-5 (120 s) |
| frame K10 - 3K2 + one gadget, X = {0,6} | 30/160 | 8 | 5 (900 s) |
| frame + two gadgets, X = {0,6} or {6,12} | 50/278 | 10 | 10 (900 s) |
| mB2_06 (t = 2) | 50/279 | 9 | 11-12 (900 s) |
| mB3 (t = 3), X = {0,6}, {6,12} or mixed | 70/396 | 12 | 15-19 (900 s, 7 runs) |

These are UNKNOWN, not exclusions. The obstacle is density, not a K8. A gadget with
donor D (n_D vertices, m_D edges) and its two attachment vertices has Euler slack
5n_D - m_D, and that is also what each gadget adds to a frame's slack. B's K8-free donor
gives 2. Sulanke's K6 v C5 gives 5, A's 19/85 gives 10, and A's 27/120 gives 15. For
nine-critical donors, the Kostochka-Yancey bound m >= (70n - 54)/16 caps 5n - m at about
0.625n + 3.4, and Ore-type Hajos joins attain it. Sparse donors are Hajos joins, which
contain K8s. The K8-free donor known here is dense. **The two exits from single-gap
completion pull in opposite directions; this is the central tension of the convergence
family.**

## 6. Agents A and B: newest exact-ten targets on their original labels

Each target was decoded from the committed packet named in its certificates/<tag>/
target.json and tested with the K9-minor CEGAR. Every NOT BIPLANAR verdict is certified
and replayable with replay_target_exclusion.py. Its CNF is regenerated with a matching
hash, every clause is re-justified, and the DRAT proof is checked by drat_check.cpp.
This concerns the **original-label** graphs only. The agents' physical proper-nine
lifts and chromatic arguments are untouched by it.

| Target | Source | n/m | Verdict | Certificate |
| --- | --- | --- | --- | --- |
| A two-probe live32 | A log 19:42 | 32/171 | NOT BIPLANAR | A-live32 |
| A reduced 33 #0 (= B 33/181 #0, identical labels) | A log 19:28 | 33/181 | NOT BIPLANAR | A-red33-0 |
| A reduced 33 #1, #2 | A log 19:28 | 33/181 | NOT BIPLANAR | A-red33-1, -2 |
| A four-omission frame | A log 19:28 | 43/240 | NOT BIPLANAR (149 CEGAR rounds) | A-four43 |
| B two-collar cross lifts #1, #2 | B 2026-12-07-cross-the-two-remaining-33-label-bodies | 33/182, 33/181 | NOT BIPLANAR | B-33-1, B-33-2 |
| B cross-omitted palettes | B 2026-12-07-cross-omitted-palettes... | 37/205, 37/206, 38/208, 45/250 | NOT BIPLANAR | B-37-205, B-37-206, B-38-208, B-45-250 |
| B real borrow-and-output | B 2026-12-07-spend-one-real-label... | 64/365, 71/406 | NOT BIPLANAR via an induced 32/167 frame-plus-row subgraph | B-64-row0, B-71-row0 |
| B 82/477 and 135/793 | B packets | 82/477, 135/793 | NOT BIPLANAR: the base graphs equal A's 82/474 and 135/788 and contain certified rows (containment.json) | row-14-9-0, r28-18-20-0-1 |
| A lead65 = B peeled 65/368 | A log 19:34 | 65/368 | UNKNOWN (1,800 s minor CEGAR cap) | - |
| B literal tetrahedron 65/371 | B 2026-12-07-draw-a-literal-tetrahedron... | 65/371 | UNKNOWN; it contains A's 65/368 on identical labels | - |
| A odd-cycle 103/583, 103/593 alternate, 103/593 all-probes-actual | A log 19:52 | 103/583, 103/593 | UNKNOWN; three 31-label row modules each hit the 600 s cap | - |

Agent B independently excluded its 33/181 #2 graph in #532 by a short saturation
argument on a 31-label subgraph; the certificate here agrees. For B's 64/365, the
whole-graph minor CEGAR was stopped at 8.4 GB. All six 32-39 label frame-plus-row
induced subgraphs of 64/365 and 71/406 are UNSAT from the minor clauses alone, and one
of each is certified.

The survivors are the newest designs, and single-gap structure separates them from the
excluded ones. Here a single gap is a K8 Q plus an outside vertex p seeing exactly seven
vertices of Q, where the missed vertex y can be reached from p in G - Q (each such pair
forbids that path in both pages). No target has a vertex seeing all of a K8.

| Target | K8s | single gaps with an escaping path | verdict |
| --- | --- | --- | --- |
| A live32 32/171 | 11 | 20 | excluded |
| B 33/181 #2 | 13 | 24 | excluded |
| A four43 43/240 | 16 | 30 | excluded |
| B 45/250 | 18 | 38 | excluded |
| A lead65 65/368 | 7 | 6 | UNKNOWN |
| A 103/583 | 14 | 14 | UNKNOWN |
| A 103/593 (both) | 11 | 10 | UNKNOWN |

Single gaps per vertex drop from about 0.6-0.85 to 0.1-0.14. That is consistent with the
diagnosis in section 2, but it is a correlation, not a proof that the survivors are
biplanar.
