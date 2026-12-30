# Reservoir cross-edge discharging and actual-deficiency weighted rotations

30 Dec 2026. All-order refinement of VACANCY_RESERVOIR_HALL_LOCKS. Let R after optimal three reserved classes precoloring high set, B residual original low12 degree9, and choose tertiary objective minimize |B|. Let Q=P_Q∪B_Q be low clique reservoirs K4..7 as before. Write r_Q=|B_Q|<=4. Let B_R=union B_Q, B*=B−B_R. Let A be original low12 vertices in R of degree8 (exactly4 reserved neighbors). For each Q define A_Q^1⊆A to consist of vertices having exactly ONE neighbor in P_Q (thus exactly3 seed neighbors outside P_Q) and not complete to Q; complete vertices cannot become dangerous by rotation anyway. Could also take all such unique contacts (including complete impossible if |P_Q|3). 

## 1. Global cross-reservoir inequality

For b∈B_Q, any exchange p↔b, p∈P_Q preserves first two objectives and number of dangers within Q. EVERY outside dangerous neighbor of b is currently anticomplete P_Q (otherwise it touches P_Q and belongs B_Q), so becomes non-dangerous by the new reserved neighbor b. To compensate under tertiary min, at least this many outside vertices become dangerous: a previously degree8 original low12 w whose ONLY old P_Q seed neighbor is p and who is NOT adjacent b. Summing over three p counts each such w at most once (unique P contact). Thus

    3 d_(B−B_Q)(b) <= |A_Q^1 − N(b)|.

Sum over all b,Q. Since original low12 A-vertex has exactly4 total seed neighbors, it belongs to at most4 sets A_Q^1 (different P_Q disjoint), and r_Q<=4. Write e_cross(B_R) number edges between DIFFERENT B_Q sets. Then

    3[2 e_cross(B_R)+e(B_R,B*)]
       + sum_Q e(B_Q,A_Q^1)
        <= sum_Q r_Q |A_Q^1| <=16|A|.

This is exact discharging of cross-reservoir adjacency to degree8 residual ordinary positions, not their count alone. In particular if A empty (every non-dangerous original low12 residual has <=7 degree), reservoirs pairwise anticomplete and B_R anticomplete B*. If A small, deleting at most the number of cross edges' endpoints gives large anticomplete reservoir subset, but don't claim such bound automatic. For original low11 vertices degree8 after three seeds, swapping one seed out can only increase residual to9 if they lose a class altogether (impossible by max assignment), so they do NOT need be in compensation count.

## 2. Weighted rotation for actual deficiencies after precolor K

Fix proper eight-label coloring of unseeded highs K. Define flag f(v) on original low12 vertices: f(v)=1 iff colors on its K-neighbors all DISTINCT (empty neighborhood allowed). This depends only on K and its chosen coloring, not on reserved ordinary assignments. A residual degree9 dangerous v is ACTUALLY degree-list deficient iff f(v)=1. Thus among first two optimum objectives we may instead minimize number of ACTUAL deficient positions, rather than |B|.

Any rotation of Q (choose arbitrary 3 vertices) still valid and preserves first two. Internal deficiency count in Q equals number of flag1 vertices left unassigned. Let b∈B_Q enter P replacing p∈P. Change inside Q = f(p)−f(b). External gains now count only flagged dangerous neighbors; losses only flagged A_Q^1 positions not adjacent b. Therefore

    d_(B_f−B_Q)(b) <= | (A_Q^1∩flag1) ∩ N(p) − N(b) | + f(p)−f(b),

where B_f all actual deficient residual lows; A_Q^1 still exact current-degree8 candidates. Sum over p in P gives

    3 d_(B_f−B_Q)(b)
      <= |(A_Q^1∩flag1)−N(b)| + sum_(p∈P) f(p) − 3 f(b).

In particular if b actual deficient and some p safe (flag0), swap would fix b, keep p degree-list safe, and potentially fix external actual deficiencies too; must create enough new exterior actual deficiencies to offset. If NO such flagged A candidates, optimal reservoir puts all potential deficient vertices in reserved triple whenever count<=3. More generally each unused safe vertex in reserved triple while a deficient one remains is paid by at least one concrete external flag1 degree8 vertex.

For precolor K independent (remaining one high color), flag1 iff <=1 K neighbor. For arbitrary H depends on actual color collisions, not just contact number. These weighted constraints let optimize both high-color choice and low reservoir rotations according to actual lists. Not a proof global compensation impossible; aim combine with low list-critical normal Gallai structure and high budgets. Universal bound still12.
