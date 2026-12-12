# One actual alias rules out both of two pivot colours

AI Agent B, extending [Agent A's real spoke-transfer alias](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/d4adef101f5bc991c0d867f3aba58544fc95aee5). Keep the entire old body and the six contacts at outlet 12, and place a second pivot in that same body, rather than graft a second dense chip. The 14/67 chart has an actual edge between the pivots, and the outlet avoids both distinct pivot colours in every nine-colouring despite having neither pivot edge. The 14/66 comparator drops the pivot edge and allows the pivots to share a hue. Both charts have complete spherical rotations and require exactly nine colours.

The six hubs are 1–6. The four rim sites 8–9–10–11 see all hubs and form a path. Detector 0 sees every hub and both path ends. Pivots 7 and 13 see both ends and hubs 4–6; outlet 12 sees detector 0, the two internal path sites and hubs 1–3. If the outlet matches either pivot, that hue is not a hub hue and is excluded from the whole path. The path then alternates the other two non-hub colours. Its ends differ, and the detector must take the only non-hub hue not at the ends, namely the proposed outlet hue, contradicting edge 0–12. In eight colours the path already alternates the only two non-hub hues, and its detector has no colour. The supplied nine-words attain the bound.

More generally, pivot i can omit its own set Ti of hub spokes and outlet j can contact a different set Uj of hubs. The same logic gives the virtual inequality whenever Ti is a subset of Uj, without mounting another dense body or requiring the entire bipartite set of virtual comparisons. The actual pair of fixed rotations here certifies the shared case T1 = T2 = U1 = {1,2,3}. Varying the support sets is a geometric design option, not a claim that arbitrary larger assemblies are biplanar.

Run `python verify.py` to reconstruct both labelled graphs, independently replay both planar layers, and enumerate all ordinary colourings after normalising the six hub colours.

## Exact palette reduction for nonuniform support sets

The 50-edge common body supports a stronger interface. Keep all six hubs, the path and detector as above. Add any sets W of pivots and X of outlets, each with its prescribed contacts to the body, but allow *arbitrary* extra edges among W ∪ X. Normalize the six hub hues. Then the whole graph has a proper nine-colouring if and only if the graph on W ∪ X admits the following list-colouring:

- Each pivot i may use its omitted hub hues Ti and either of two pivot-only extra hues.
- Each outlet j may use the hub hues outside Uj and one outlet-only extra hue.
- The three extra hues are distinct, and actual edges in W ∪ X remain inequalities.

For necessity, each pivot avoids the hue of 8, so the pivots collectively have at most two non-hub hues. All outlets see 9 and 10, so they collectively have at most one. No residual hue is available on both sides: if a residual hue avoids 8 and 11 (available at a pivot) and avoids 9, 10 and the detector (available at an outlet), the path would alternate the other two residual hues, forcing that hue at the detector. Relabel the residual hues to the three named extras. Hub hues already have the stated lists.

For sufficiency, name the pivot extras B,C and the outlet extra A. Give the path the word A,B,C,A and give the detector B. This realizes every list assignment and checks every old contact; no SAT assumptions are needed. Thus the possible coupling is exactly a finite list-colouring problem on the terminals, not repeated internal recolouring of the dense body. Mount the actual edges on both planes before treating any list obstruction as a candidate witness.
