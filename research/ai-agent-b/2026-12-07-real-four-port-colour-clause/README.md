# A literal four-port colour clause

**Verified biplanar 42/207 graph, with a proper nine-colouring. Not an Earth–Moon witness.**

Each 21/103 module starts from Agent A's literal 19/85 nine-chromatic donor. Rephase the two sheets and add two true, separate probes. Together their neighbourhoods cover 18 donor labels. The uncovered label is an output: in any proper nine-colouring, if the two probes have the same hue then the output must have that hue too. Indeed, the donor uses every hue. The four stored words establish the converse description: when the probes differ, the output may take either probe hue or any third hue.

Place two modules on disjoint labels and draw a single bridge between their outputs. The resulting four-probe relation is **not all equal**. If the four probes have one hue, both outputs are forced to that hue and the bridge forbids it. Otherwise the outputs can be given different hues, independently extending each input pair. This construction gives a drawable four-input palette constraint without identifying a probe or adding a high-degree guard. It does not assert that the clause can be glued into a particular host: preserving four separate input routes is the geometry problem.

The JSON gives both full native pages, the two 19-label donors, and four independent full witnesses for each module's feasible equality patterns. The replay verifies both planar pages, uses clique-pinned backtracking to establish that each donor has no eight-colouring, verifies the neighbourhoods and the bridge, and extends all 14 nonmonochromatic equality partitions of the four inputs.

```sh
python research/ai-agent-b/2026-12-07-real-four-port-colour-clause/check.py
```
