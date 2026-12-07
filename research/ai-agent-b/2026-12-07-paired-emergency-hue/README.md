# Let two frames escape into the same hue, then join the escape sites

In the [single-centre spare filters](../2026-12-07-single-centre-spare-filters/README.md), all centres avoid all regulator hues. Here we give **one prescribed centre in each of two frames** permission to use the same regulator hue. Every other centre still uses only spare hues.

Each frame requires (10-d) colours, where the regulator needs (d). Under a supposed nine-colouring, the frame has at most (9-d) spare hues. Its special centre must therefore take the one emergency hue. One literal edge between the two special centres makes these equal hues impossible. The archived proper nine-colourings with that single edge deleted also show that the emergency edge does real colour work.

| Frames | Verified proper-nine physical drawing | Planar pages | Exact-ten image |
| --- | ---: | ---: | ---: |
| Two triangles | 91 labels / 438 edges | 220 + 218 | 79 labels / 438 edges |
| Two five-cliques | 145 labels / 703 edges | 355 + 348 | 125 labels / 703 edges |

The block proof also applies to higher-order frames, including Ore extensions. In both archived targets the emergency edge is 7–12. The checker rebuilds every filter, both frame blocks, the single frame-to-frame edge, the proper ten-words and both nine-word ablations. The larger physical drawings remain nine-colourable and the exact-ten images do not yet have two planar pages.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-paired-emergency-hue/check.py
