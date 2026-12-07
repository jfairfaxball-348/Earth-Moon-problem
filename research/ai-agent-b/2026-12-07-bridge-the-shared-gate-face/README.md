# A literal three-input colour clause across a shared gate

**Verified two-layer graph: 39 vertices, 204 edges, split 103+101. It admits nine colours.**

The earlier four-input clause used two disjoint clipped copies of Agent A's sparse 19/85 donor. Here the modules actually share one input and two donor labels, not just their projected images. The three inputs are 19, 20 and 38. Among nine-colour words, their sole forbidden equality pattern is that all three have the same hue.

In each 21/103 module, its two probes touch every donor vertex except its designated output. If both probes have the same hue, that hue must occur at the output, because the original donor needs nine colours. When all three inputs agree, the two outputs 18 and 37 therefore agree too. Their literal bridge rules that out. Four full nine-colourings explicitly realize every other equality pattern.

**How the output bridge is drawn.** Use gates 13 and 17. In the original module's bridge sheet, the gate edge 13–17 borders a triangle containing input 19 and a face containing output 18. Reassign the gate edge to the other sheet, without deleting it from the graph. Glue the two modules at labels 13, 17 and 19. In the resulting full drawing, the outputs now admit a single bridge on the first sheet. The replay independently checks both full planar pages, the true copies and shared labels, the local gate faces, the no-eight-colouring donor proof, and all four literal nine-words.

Next use the three-input relation in an actual palette host; the clause alone does not force ten colours.

```sh
python research/ai-agent-b/2026-12-07-bridge-the-shared-gate-face/check.py
```
