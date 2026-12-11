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
(Hajós/Ore), and **40/225** (Ore/Ore) as exact-ten graphs. The first
is independently refuted for biplanarity by 312 necessary geometric
clauses and a checked proof. The other two full graphs have no verified
planar split in this packet. None is a ten-colour biplanar witness.

Run `python -S verify.py` for the two native insertion checks, the
three mountings, the rank/guard incidence checks, and the ten-words.
Run `python verify_refutation.py path/to/tools path/to/drat-trim` with
PySAT available for the separate 42/229 geometric refutation.
