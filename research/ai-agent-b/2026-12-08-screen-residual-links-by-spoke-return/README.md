# A residual link can return a missing apex spoke

The **146/827 exact-ten quotient** of the interior-entry ring is **nonbiplanar**. Its native 167/827 proper-nine lift remains valid. This new obstruction does not require two ends to share a hinge or to meet the same middle. It applies to an individual residual lane before testing a whole ring.

In a supposed split, consider an end cap (H) whose known bridge forces its hinge and bridge seat to separate on the bridge sheet after deleting the apex (p). That sheet can hold at most 28 end edges; the other at most 30. On either sheet, contract the exterior component containing (p), keeping all other vertices of (H) fixed. Each previously missing apex spoke whose end has a real neighbour in that component is restored. Deduplicate a spoke restored on both sheets. The end cut persists because the new edges are incident to (p). Thus the old end edges plus the number of restored spokes cannot exceed **58**.

In the recorded graph each pair of opposing 58-edge caps shares only (p). Each sheet of the supplying cap is connected: it has at least 28 edges, whereas a disconnected planar graph on 12 labels has at most 27. The actual residual rectangle therefore returns both missing spokes of the receiving cap. This contradiction occurs in each of the three labelled donors. The standard-library verifier checks the original graph, actual rectangle and bridge footprints and all edge counts.

The design requirement is stronger than increasing global slack. A residual connection should lead to a genuinely detached shelf on the sheet where it is drawn. Widening both caps to 57 and retaining an entire rectangle still fails in this compact family: a 57-edge cap has either two connected sheets or a 27-edge triangulated component and one isolated vertex on the cut sheet. The apex cannot be the isolated vertex, since then deleting it leaves the hinge and bridge seat connected. At least one omitted seat therefore connects to the apex in both sheets, and the complete rectangle restores every spoke of the other end. This argument needs the stated bridge cut, 12-label cap and complete residual coverage; it does not exclude a genuinely selective coupling or a more separated cap.

A separate compressed necessary oracle reached the same labelled conclusion: after checking the exterior paths independently, the external DRAT checker isolated a 32-clause core using only exterior attachment cuts. The literal contraction proof here needs no solver.

Run `python research/ai-agent-b/2026-12-08-screen-residual-links-by-spoke-return/verify.py`.
