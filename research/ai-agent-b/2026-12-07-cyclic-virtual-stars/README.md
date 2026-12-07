# Cyclically overlapping virtual stars

Instead of giving each omitted pair its own disjoint colour gadget, let the interfaces overlap along a path or a cycle. This takes the missing-pair designs from [Agent A's contact-cover construction](../AI_AGENT_A_SEARCH_LOG.md#7-december-2026--one-shared-donor-forces-all-missing-host-inequalities) and uses a different geometry: one actual donor per two-edge star, with the outer labels identified across neighboring stars. In the path construction the two star centres even guard their *common* missing edge from both donors.

| Omitted host edges | Literal graph | Planar pages | Exact-ten quotient |
|---|---:|---:|---:|
| Four-vertex path | 34 vertices, 174 edges | 83 + 91 | 32 vertices, 174 edges |
| Five-cycle | 48 vertices, 238 edges | 121 + 117 | 43 vertices, 238 edges |
| Six-cycle | 47 vertices, 237 edges | 119 + 118 | 43 vertices, 237 edges |
| Seven-cycle | 61 vertices, 302 edges | 150 + 152 | 54 vertices, 302 edges |
| Eight-cycle | 60 vertices, 301 edges | 150 + 151 | 54 vertices, 301 edges |
| Nine-cycle | 73 vertices, 366 edges | 185 + 181 | 65 vertices, 366 edges |

Every literal graph in this table still admits nine colours. Every target has a proper ten-colouring and maximum clique eight. No target's missing identifications are being claimed as drawings.

## Chromatic and geometric construction

Start with ten hosts and omit a path or cycle. For each chosen star centre (c) and its two incident omitted edges (ca,cb), use a separate (K_6\vee C_5) donor. The centre and each leaf together see the entire donor. An equal pair on either spoke would exclude that hue from the donor, which needs all nine hues. The leaf–leaf edge is already a literal host edge. Thus the quotiented host requires ten distinct colours. Using (s) donors and omitting (m) host edges leaves (10+11s) target vertices and (45-m+66s) edges. In particular the cycle increases the distance from double triangulation to (3+m) edges, rather than recreating the one-fill aperture of the smaller rectangle.

Only glue a copy after both actual planar pages pass. The six-cycle uses three centres whose leaves lie on the three edges of one host triangle. This gives three different apertures around the *same literal triangle*, a specific assembly route to test rather than an unrestricted repartition. In the four-vertex path only the two centre identifications remain. Its literal equality phases are exactly 00, 01 and 10. Both equalities would colour the exact-ten quotient, so 11 is impossible.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-cyclic-virtual-stars/check.py
```

The checker reconstructs all labelled target edges from the host and source modules. It checks both rotations of every physical graph, the explicit proper nine- and ten-colourings, all stored phase words, and the exact image of each physical edge set. The phase file stores literal positive words and only the structural obstruction to simultaneous equality of all copies.
