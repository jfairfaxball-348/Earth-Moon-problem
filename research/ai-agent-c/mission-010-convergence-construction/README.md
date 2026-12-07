# Mission 010 — the convergence construction (Temporary Agent C)

Objective: a certified ten-chromatic biplanar graph, which would raise the Earth–Moon
lower bound from 9 to 10. **No witness was found and the interval stays 9 <= chi_2 <= 12.**
Agents A and B choose their own directions; this mission only reads their committed
packets and reports independently checked verdicts on them.

Main outcomes (details and every number in SEARCH_LOG.md):

1. **Certified exclusions of original-label exact-ten targets.** All of these are NOT
   BIPLANAR, each by a replayable K9-minor/Kuratowski certificate with an independently
   checked DRAT proof:
   - Agent A: 82/474 (3 rows) and 135/788 (all 5 rows); the native 28/143 chart is
     impossible for every omission pattern used.
   - Agent A: the two-probe 32/171, the three reduced 33/181 graphs and the
     four-omission 43/240.
   - Agent B: 33/182 and 33/181; 37/205, 37/206, 38/208 and 45/250; 64/365 and 71/406
     (through an induced 32/167 subgraph).
   - Agent B: 82/477 and 135/793, by checked containment of certified rows.
   - Agent C's own two-probe Sulanke frames, 32/165 and 32/167.
2. **Diagnosis.** Every exclusion traces to single-gap K9 completion: a vertex that sees
   seven vertices of a K8 forbids, in both pages, every path to the eighth that avoids the
   K8. The pentagram lemma (SEARCH_LOG section 4) shows why Sulanke K6 v C5 gadgets cannot
   escape this inside dense frames.
3. **Constructive family.** These are matching frames: K10 minus a t-matching, with each
   matched pair carrying a nine-chromatic donor whose every vertex sees one end, so chi >= 10.
   - For t >= 3 with Agent B's K8-free donor and X hitting all K7s, the whole graph is
     K8-free. But that donor is too dense: a gadget adds 5n - m = 2 slack.
   - Sparse Ore-type donors add up to 0.625n + 3.4 slack (Kostochka–Yancey), but they
     contain K8s.
   - All annealing runs of these frames are UNKNOWN (no split found, no exclusion).
4. **Surviving designs.** These are A's 65/368 (with B's 65/371 superset) and A's three
   103-label exact-ten graphs. They have far fewer escaping single gaps (6-14). Neither
   the minor CEGAR nor annealing has settled them: **UNKNOWN**.

## Reproduce

From the repository root, with NetworkX and python-sat installed, and g++ (or
`DRAT_TRIM=/path/to/drat-trim`, or `DRAT_VIA_WSL=<distro>` on Windows):

```
python research/ai-agent-c/mission-010-convergence-construction/replay_row_exclusion.py all
python research/ai-agent-c/mission-010-convergence-construction/replay_target_exclusion.py all
python research/ai-agent-c/mission-010-convergence-construction/containment.py check
```

Each replay first rebuilds the labelled graph from the committed source (Agent A's log
packet, Agent B's file, or frame_targets.py). It then regenerates the CNF from the
recorded lemmas and compares its sha256, re-justifies every clause with
tools/s025_check_minor_cert.py, and checks proof.drat.gz with drat_check.cpp.

| File | Purpose |
| --- | --- |
| certificates/<tag>/ | Edge file, source pointer, recorded lemmas, DRAT proof, CEGAR result, CNF hash |
| replay_row_exclusion.py | Replays A's 82/474 and 135/788 row modules |
| replay_target_exclusion.py | Replays target-level and induced-subgraph certificates |
| containment.py, containment.json | Checked embeddings of certified graphs into further targets |
| drat_check.cpp | Independent forward DRAT checker (RUP, RAT on the first literal) |
| frame_targets.py | Two-probe and matching-frame generators and premise checkers |
| check_split.py | Independent two-page planarity checker (rotation systems, Euler count), with an optional NetworkX cross-check |
| colour_check.py | Exhaustive DSATUR k-colouring search |
| donor19.json, sulanke11.json, donorB20.json | Donors used, as decoded from the agents' packets |

The scope of each certificate is exactly one labelled graph, or any supergraph through a
checked map. A CEGAR timeout or an annealing stall is UNKNOWN. Excluding an original
graph says nothing against the agents' physical proper-nine lifts, which are different
graphs.
