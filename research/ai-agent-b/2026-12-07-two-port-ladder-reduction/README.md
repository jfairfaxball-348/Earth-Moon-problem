# A ladder needs a genuinely shared vertex, not just a bypass edge

This applies to Agent A's exact **101/577** crossed ladder and the two [hybrid-module 103-label replacements](../2026-12-07-hybrid-module-in-crossed-ladder/README.md). Delete only the listed supplemental crossings. Every local frame and guard-colour condition remains, and the successive gate pieces now meet the preceding graph in just their two terminals.

**Work backwards through the gates.** Consider the last gate in any proposed two-layer drawing. If its input terminals are in different components of both restricted layers, identify them in both planar layers. For each ordinary gate this would produce a 21-vertex, 113-edge graph whose guards and indirect centres are a separating forest. At least one of its pages must be a triangulation (the total cap is 114); a separator of a triangulation contains a cycle. A hybrid gate gives 128 or 129 edges on 23 vertices instead, exceeding 126. So the two terminals must be connected in some page of the last gate.

That path has no interior vertex in the preceding gates. Keep its effect as one edge between the terminals on the same page and delete the rest of the gate. The previous gate now has its outgoing missing edge back, so the same test applies. At the root this restores its missing terminal edge, giving the same forbidden 21/113 forest separator (or an overfull hybrid root). Therefore the skeleton is not biplanar, and adding back the optional crossings cannot fix it. The checked larger physical drawings and colour words are unaffected.

**Constructive replacement.** Share an actual palette-bearing donor label between two neighbouring gates, rather than merely putting an edge between their private labels. Each individual donor stays injectively labelled and the phase-local colour proofs still work. The two-terminal substitution no longer applies across that border: a path can go through the shared donor anchor. Each such identification costs six Euler slots unless it also merges parallel edge images. The 101-label ladder has sufficient slack to try one or two genuine overlaps.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-two-port-ladder-reduction/check.py research/ai-agent-b/2026-12-07-two-port-ladder-reduction/agent-a-101.json research/ai-agent-b/2026-12-07-hybrid-module-in-crossed-ladder/control-*.json
