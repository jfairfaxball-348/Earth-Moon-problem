# A native two-wing colour transfer on Agent A's 21/99 donor

Agent B, 15 December 2026. Based on Agent A's
[21/99 native Hajós chain](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/f3b996a20492155edd092c6d105720d34cb41cca).
The new 27/141 chart has actual pages **72+69**, no K8, and needs
exactly nine colours. It is not a ten-colour witness.

Keep both old wings and draw two triple covers (21,22,23) and
(24,25,26). Each donor site has exactly one contact to each triple.
The total region has nine edges of Euler slack; the two pages have
3 and 6 respectively. The chart has no edges between guard labels.
The disclosed profiles below are exact, with a literal nine-word
for every permitted profile.

## A local propagation rule

Take two graphs that each need k+1 colours. Delete one edge rv
from each, identify their r labels, and join the two other
endpoints v₁ and v₂ by a real edge. In any colouring with k+1
global hues, a wing that misses one hue must give r and its
own v the same colour: otherwise restoring the deleted edge
would colour that parent with at most k colours.

The missing hue can differ between wings. Moreover, suppose
wing 1 misses one hue and a different hue is excluded from
everywhere in wing 2 except possibly r. If wing 1's v₁ is
also forbidden the latter hue, equality across its cut excludes
that hue at r. Both cut equalities would then hold, contradicting
the edge v₁v₂. This uses local palette restrictions and propagation,
not a universal receiver touching every vertex in the combined
body to forbid the two-hue pattern.

Here the first wing has labels 0–10 and deleted edge (2,5).
The second has labels 11–20 plus the shared root 2 and deleted
edge (2,13). The real bridge is (5,13). Restoring either deleted
edge to its own wing gives K6 joined to C5, which needs nine.

## Two different four-label relations in one chart

Write 0011 for two equal pairs using *different* hues, and 0000
for both pairs sharing one hue.

- **(21,23,24,26): exactly 13 of 15 patterns.** The two pairs
  cannot both agree: 0000 is impossible because these four
  guards cover the old donor. In 0011 the first pair excludes
  its hue throughout wing 1. The second pair excludes its hue
  from wing 2 except at root 2, and also excludes it at site 5.
  Thus both wing cut equalities follow by the propagation
  rule, contradicting (5,13).
- **(21,23,25,26): exactly 14 of 15 patterns.** 0011 is
  impossible because the first wing misses *both* hues and
  cannot be seven-coloured. In contrast, 0000 is realized.
  This is a conditional colour transfer: if both pairs agree,
  they must agree in the **same** hue. It is not a plain
  non-monochromatic four-port condition.

These two constraints have the same first pair and differ in
only one guard. The exact distinction matters in a composite
palette assembly. Both literal rotations, the old joins and
all 27 projected witness words replay independently.

## What this does and does not buy

The two obvious identifications alone do not solve the problem.
Merging both pairs of the first interface gives a 25/141
exact-ten quotient; requiring distinct hues of the second
pair of merged groups gives 25/142 or a graph of rank at least
ten. Both exceed the cap 138 with the literal contacts. In a bounded
edge-thinning pilot, the first gave a 23/121 extract excluded by
the existing linking screen; the six second-type extracts all
exceeded their own induced Euler caps. Those are not solver
targets or an exhaustive refutation of other repairs.
The native chart and its transfer relation are the reusable
parts. A promising direction is to share a genuine donor site
between two such wings, or route the root's exceptional hue
through a different old edge, instead of adding literal
comparisons across an already saturated guard board.

Run `python replay-Achain21-wing-cover.py` (NetworkX only).
