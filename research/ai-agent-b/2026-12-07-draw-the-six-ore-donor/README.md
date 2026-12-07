# Draw a nine-colour donor from a six-Ore body

Here is a literal **14-vertex, 65-edge, nine-chromatic biplanar donor**, with two checked pages of **32 and 33 edges**. Its three shared anchors are the universal labels **2, 3, 4**. The other eleven labels form a six-chromatic Ore body with 29 edges and connected complement. It is a different palette donor from the usual K6 joined to a pentagon.

The inside body combines an old K6 missing edge 0–1 with a fresh K5. The five fresh vertices are split between nonempty sets adjacent to 0 and 1. A five-colouring of the old K6 with that edge removed makes 0 and 1 agree. The fresh K5 then cannot use their common hue and is left with only four colours. The explicit nine-word restricts to a six-word on the body, and the supplied five-words after each body-vertex deletion establish vertex-criticality. The literal K3 adds three colours because it is joined to every body vertex.

This is a verified nine-colour building block, **not** a lower-bound advance. In particular the full universal cone over it has 79 edges on 15 vertices, one above the combined planar cap. The useful next geometry is a partly guarded chart or a real shared sector, not an unchanged full cone.

    python audit.py literal-14-65.json five-words.json

## A literal guard aperture

Add guard 14 with nine real contacts, split four and five across the two sheets. The [15/74 drawing](guarded-15-74.json) has **36+38** actual edges and a checked proper nine-colouring. Its residual labels are **0, 4, 7, 11, 13**. Both pages of this particular chart are connected, so it is not the disconnected centre needed for a private crossbar. Its use is as a different local donor or a shared wing.

    python audit.py literal-14-65.json five-words.json guarded-15-74.json
