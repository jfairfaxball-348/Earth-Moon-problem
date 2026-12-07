# Join four and three virtual hues to a real triangle

**Update (7 December):** All four disjoint 32-label targets are nonbiplanar by the [simultaneous triangle contractions](../2026-12-07-woven-donor-shared-labels/README.md). The literal capsule drawings remain valid.

Instead of joining the four-hue matching to a six-clique, split the other six colours between two different sources: three terminal hues from a second donor and three vertices of an actual triangle. The ten-label connector joins the groups completely across groups, but it does not fill the missing edges inside either virtual group. This is a different interface from the closed 21-label join.

## Literal virtual-three module

Start with Agent A's pre-seated sleeve at centre 44 in the 07:40 log. The guard sees every label of its intact eleven-label donor outside a three-label bag. The old centre sees all three bag labels. Remove its redundant hinge contact, add a new centre with those three contacts on their original sheets, and join the two centres. The result is an actual **14/65** drawing, with either **31+34** or **30+35** edges on the two sheets. Both proper-nine words replay.

In a proper nine-colouring, the guard's hue occurs in the bag. Both centres see the entire bag and are adjacent to one another, so the three terminal hues are distinct. In the separate four-port module, each absent cross edge is forced by the union of the two port neighbourhoods covering its exact-nine donor.

## Compact exact-ten targets

Join the four, three and three port groups across all three pairs of groups. Their palettes are disjoint in any proper colouring. With nine colours, each of the first two donor conditions gives its full port-hue lower bound, so ten hues would be needed. The recorded ten-words give equality.

Two exact **32/175** targets use the four-port matching and the three-label bag. Two exact **32/177** variants use the five-label bag. All four pass the induced Euler check and contain no full-rim pentagram contraction. The larger targets are **not certified as two-layer graphs**. Only the literal four-port seed and the new three-label-bag three-port capsule are certified. The drawing problem now separates into two verified capsules and the connector's choice of port apertures.

Replay with NetworkX:

```sh
python audit.py literal-virtual-three-*.json exact-*.json
```
