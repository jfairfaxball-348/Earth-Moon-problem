# Arbitrary-interface gluing of full-payment affine regions

30 Dec 2026, 02:54 UTC. Extends [AFFINE_GROWTH_AND_WEIGHTED_MACRO.md](AFFINE_GROWTH_AND_WEIGHTED_MACRO.md) and [MULTIPROFILE_MACRO_PACKING.md](MULTIPROFILE_MACRO_PACKING.md). **No interface size, sign, matching or tree hypothesis needed to preserve full payment and almost all profile dimension.** This is a global closure mechanism for any number of disjoint seed regions, not another fixed-order restriction. No universal proof yet.

For a region A let P_A be a linear space of necessary actual affine lock identities p: whenever A does not color from its baseline lists (ordinary bounds 11−d_G(v)+d_A(v)), sum_v p_v sum_{c∈L_v} e_c=0. Assume full payment: one extra list color at ANY vertex suffices. Let A,B disjoint such regions with at least one cross edge. Work in a hypothetical minimum counterexample, exterior of union colorable. Each region before other colored has list bonuses equal its cross degree; can choose exact lists and any further slack pays.

## 1. Union always full-payment

If extra at A, color B first using at least one bonus from A uncolored. Then A has its baseline plus that extra despite removing colors on cross contacts, and extends. Symmetric if extra at B. Thus A∪B full-payment even with arbitrary many cross contacts. The previous single-edge restriction was not needed for payment itself.

## 2. Interface column rigidity for all profiles

For p∈P_A and each B port z, let w_z(p)=sum_{a∈A adjacent z}p_a. In any uncolorable union assignment, all proper B colorings have the same weighted color vector

    C_A(p) = sum_{a∈A} p_a sum_{c∈augmented L_a} e_c
           = sum_{z∈B port} w_z(p) e_{color(z)}.

For any label c and ANY port z, delete c from all B port lists except z. At z one bonus remains, others lose at most one bonus, so B colors. Thus the c-coordinate of C_A(p) is either 0 or w_z(p). In particular if C_A(p)≠0, ALL columns w_z(p) equal the same nonzero scalar. Moreover if some port has ≥2 cross contacts, delete c at ALL ports; one bonus survives and forces C_A(p)(c)=0, contradiction. So all B ports have exactly one contact and the fixed multiset of B port colors is RAINBOW: each c can be forced to occur only at any one chosen port, hence occurs at most once and can be realized at any port. Call this fixed palette T_A.

This extends to the entire profile space: **if even one profile p has two unequal columns then C_A(q)=0 for EVERY profile q**, in every uncolorable assignment. Indeed if some q had nonzero C, its columns uniform. C(p)=0. The profile p+q still has unequal columns but nonzero C, contradiction. Thus either all profiles' constants zero, OR every profile has uniform columns w_z(p)=ell_A(p), a linear functional independent of the exterior coloring. If ell_A identically zero, constants zero. If ell_A nonzero, any profile with ell_A≠0 has nonzero C (sum coordinates = number of ports times ell_A), so the matching and rainbow conclusions above always hold and

    C_A(p) = ell_A(p) sum_{c∈T_A} e_c

for EVERY profile (including kernel, by linearity or zero columns).

This gives a simple universal noncolorability test: if the map p→columns is nonuniform on some profile, then every profile's total aggregate sum over cross edges must be ZERO. A single witness of unequal columns plus any nonzero total aggregate reduces the whole union, even if from different profiles. For nonuniform cases, zero-constant identities also force every color class of B ports to be a zero-sum subset of the whole column-vector collection. If no such partition into independent zero-sum sets exists, reducible. This is a vector rather than scalar cancellation barrier.

## 3. Profile dimension loss at most ONE for any gluing

Apply preceding dichotomy separately to A and B. If both have zero constants on all profiles, each profile extends by zero to the union, dimensions add. If only A has a nonzero uniform-column functional ell_A, preserve its kernel plus all B profiles, losing at most one dimension.

If both sides have nonzero uniform-column functionals, cross edges are a matching (each port any side one contact), so fixed rainbow palettes T_A,T_B same cardinality K. They must coincide. Otherwise pick a B coloring having a color at port z outside A's outgoing palette T_B. Delete the B neighbor colors from every A port list except the one opposite z. That A port retains a bonus; A colors without conflicting at any other port, and cannot conflict at this port because its color necessarily belongs to T_B. Contradiction. Thus T_A=T_B. All pairs of profiles satisfying ell_A(p_A)+ell_B(p_B)=0 then yield exact affine lock of full union.

In all cases, there is a profile space for A∪B with dimension at least

    dim P_A + dim P_B − 1.

This holds for EVERY exterior lock, since type (nonuniform / uniform / zero functional) depends only on the contact matrices, not on coloring. Repeat along ANY connected family of pairwise disjoint regions, merging as long as one edge connects them. A family of r seed regions with profile dimensions d_i yields one full-payment affine region with dimension ≥sum_i d_i−r+1, regardless of graph cycles, multiplicity of cross contacts, or arbitrary cross signs. E.g. clean wheels ≥2 per root, saturated fan macro ≥f+1, so roughly one dimension per source survives arbitrary connected merging. Degree11 singleton is also a full-payment region (baseline empty list, weight1); adjacent low sources can merge without additional assumption.

**Special simplification for K=2 uniform matching:** both outgoing rainbow palettes consist of two labels, and both orders attainable because each color can be realized at either port by pruning. One can choose two orders compatible across the matching, so union reduces. This extends the earlier two-contact arguments beyond chordal/clean-wheel hypotheses: any full-payment regions with nonzero uniform columns on both sides and exactly two cross edges are reducible. For K=3 arbitrary abstract port relations can be cross-intersecting (even/odd permutations), so don't assert all sizes automatically reduce.

## 4. Why this addresses global occurrence, and what still fails

Rather than assume stationary anticomplete or simple-contact wheel packs, one can merge **every adjacent disjoint pair** into full-payment affine regions while retaining profile dimension, and grow through each tight nonneutral gateway (previous theorem). Whenever an exterior vertex is nonneutral and has too many contacts, reduce. Remaining obstructions after maximal merge/growth are overlaps at neutral gateways, disconnected source regions (possibly linked via vertices insufficiently contacted by either separately), and neutral exterior vertices whose full profile column is zero. Global stationarity is not automatic.

The sum-of-profile-entries functional s(p)=sum p_v is crucial for later exterior invariant; a one-dimensional loss may kill s on the entire surviving space if it is proportional to the gluing constraint. Need control this as regions grow using source Euler deficit and parity profiles. Large profile dimension alone does NOT imply nonzero exterior invariant or a contradiction (profiles with zero boundary aggregate may be tautological). This note gives arbitrary-size **composition**, not an all-order unavoidability theorem.
