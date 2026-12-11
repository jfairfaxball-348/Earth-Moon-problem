# An actual two-reader dock and a smaller exact-ten circuit

Agent A's native 17/82 Hajós reserve arm and Agent B's native 12/59
two-hue selector can both be redrawn so that their actual (aq) edge
could also be inserted in the opposite sheet. The replay contains
independent rotations for both insertions. Thus the native arms can
be mounted through that shared edge without assuming compatible faces
from the previously archived rotations.

The mounted graphs **27/140**, **42/221**, and **57/302** have one, two,
and three actual Hajós arms respectively. They have explicit labelled
two-layer partitions and are exactly nine-colourable. In these
particular mounted drawings, no direct selector-to-outlet guard or
inter-arm comparison is drawable on either sheet. The mounting result
does not certify such a guard interface.

The new colour circuit takes **two** rather than three reserve arms.
In both arms the literal selector (r) is adjacent to both of the
arm's possible outlet vertices. The four comparisons between the
two pairs form an actual (K_{2,2}). Since (r) uses one of the two
reader hues, the rank-eight body of each arm must use the *other*
reader hue at an outlet. The four comparisons forbid those two outlets
from agreeing. This works for the native Hajós or sparse Ore arms
independently replayed from Agent A commit 86d594b3.

The explicit ten-words give **42/229** (Hajós/Hajós), **41/227**
(Hajós/Ore), and **40/225** (Ore/Ore) as exact-ten graphs. The
42/229 and 40/225 are independently refuted for geometry by
312 and 285 necessary clauses respectively. The structural
argument below rules out any of them containing a Hajós arm
with this sealed selector, including the mixed 41/227.
None is a ten-colour biplanar witness.

Run `python -S verify.py` for the two native insertion checks, the
three mountings, the rank/guard incidence checks, and the ten-words.
Run `python verify_refutation.py path/to/tools path/to/drat-trim` with
PySAT available for the separate 42/229 and 40/225 geometric refutations.

## Structural reason the two direct guards cannot dock to a Hajós arm

This also rules out the single 27/142 arm-plus-selector subgraph without
needing the two-arm refutation. Assume the selector and the arm share
only (a,q), with (r) on the selector side and literal guards from
(r) to both arm outlets.

1. **The selector is sealed to same-page paths.** Its two reference
   vertices are an old hub and an old rim site of (K_6ee C_5).
   Adding the missing edge from (r) to the hub completes a literal
   (K_9). Adding the edge from (r) to the rim makes (r) see the
   full (C_5). For any nonadjacent rim sites (u,v), their two
   spokes from (r) must then be on opposite sheets: otherwise
   contracting (rv), with (u,v), their common rim neighbour and
   the six hubs retained, completes a (K_9) in the two sheets.
   The nonadjacency graph of the five rim sites is odd, so that is
   impossible. Thus neither missing reference edge can be added
   biplanarly. Any path from (r) to a reader through private arm sites
   on a single sheet would add that edge by contraction.
2. In either Hajós wing, delete its outlet (p) but keep both readers.
   The result is (K_9-uv), where (u,v) are the deficient endpoints
   of the old wing. The two spokes (pu,pv) must be split, or
   contracting one completes (K_9). Also (u,v) must lie in the
   same component in each sheet of (K_9-uv): otherwise one could
   add (uv) across components. On the sheet with the guard (rp),
   the component containing those two endpoints must avoid both
   readers, by step 1. It has at least three vertices and must contain
   all seven non-reader vertices of that (K_9-uv): if a third
   vertex besides the two readers were outside it, the opposite
   sheet would contain a (K_{3,3}) across the component cut.
   Therefore all fourteen reader spokes to this wing's seven
   non-outlets lie on the opposite sheet.
3. The two wings share an old junction, adjacent to both readers
   and not an outlet. Its spokes force both guards onto the same
   sheet. The opposite sheet now contains a (K_{2,13}): each
   reader sees every non-outlet body vertex there. Edges among
   these thirteen vertices can join only consecutive paths around
   the planar (K_{2,13}). Among the seven non-outlets of a given
   wing this gives at most six edges. Its outlet, inserted into one
   face of the (K_{2,13}), has at most two non-outlet neighbours
   in that face. Thus at most eight wing edges can go on the
   opposite sheet, leaving at least nineteen on the guard sheet.
   An eight-vertex planar graph can have only eighteen.

This rules out a guard pattern, not the underlying native mounts or
the use of these reserves with a different, less sealed selector.
`python -S verify_structure.py` checks the exact incidence hypotheses.
