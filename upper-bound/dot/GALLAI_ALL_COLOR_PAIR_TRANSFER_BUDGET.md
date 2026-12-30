# All-color-pair transfer budget for Gallai root components

30 Dec 2026, 15:35 UTC. Combines exact signed-XOR fixed-pair transfer with a color-forcing signature independent of pair. This is a genuinely simultaneous all-55-pairs necessary condition for one critical coloring, arbitrary many or large Gallai root components.

Fix vertex-minimal bad G, minimum-tier root forest X, U=G-X, color U by restricting a proper coloring of G-x. Exactly one X-component C0 is bad. For every initially good C define its obstruction signature D(C), subset of the eleven labels, by including:

1. any color repeated among upper neighbors of any vertex in C;
2. any color c whose baseline availability indicator l_c on C cannot be represented by a binary block-incidence solution M p_c=l_c.

For singleton C, block matrix has no columns, so criterion2 says include every available label. All definitions use actual given upper coloring.

**Signature theorem.** D(C) is nonempty; C can become bad under swaps of a single color pair {a,b} ONLY if D(C) is contained in {a,b}. Proof: colors outside that pair do not change their anchor counts or availability, so repetition outside pair gives permanent surplus, and any invalid fixed block indicator gives permanent failure of bad-list representation. If D empty, all upper contacts rainbow, lists exact degree and every color has a binary block assignment. Summing incidence equations and using column independence gives correct block palette sizes (r_B=chi(B)-1); each vertex has disjoint incident palettes by binary availability. This is precisely a bad Gallai list assignment, contrary to initially good C. Singleton direct. Consequently:
- |D|>=3: C never creates a bad defect for any single-pair Kempe swap subset;
- |D|=2: at most ONE possible unordered pair;
- |D|=1: at most TEN possible unordered pairs.

These are upper bounds: the signed-XOR model may remove many more.

## Stronger singleton signature without repeats

Suppose |D|=1, with unique obstruction label c, and baseline all upper anchors rainbow. Thus all lists exact degree. For other labels the unique binary block coefficient vectors p_b exist. Because sum all indicators =degree=M r, the indicator for c is also in column span with unique integer coefficient vector

    p_c=r-sum_{b!=c}p_b,

not binary since initially good. Some block has p_c(B)<0: otherwise a nonbinary p_c(B)>=2 would yield l_c(v)>=2 at every vertex of B by nonnegativity, impossible. If p_c(B)<=-2, C cannot become bad under any single pair (adding p_b(B)<=1 leaves negative total). Otherwise at a negative block p_c(B)=-1. Any potential pair {c,b} preserving rainbow must keep l_c+l_b invariant: at a vertex with both pair anchors present they must still be distinct, with one they exchange availability, none unchanged. Therefore p_c+p_b invariant as well. For a bad outcome both new coefficients binary, so at that negative block necessarily p_b(B)=1. The number of such b is r_B+1<=8 (noK9). Hence this no-repeat, unique-invalid signature case allows at most EIGHT pairs, or fewer by intersecting conditions at all negative blocks. Each negative block necessarily has no noncut vertex.

If repeats exist only in color c, any candidate pair {c,b} must use a label b absent at every v with a duplicate c, and no vertex can have >=3 occurrences of c (three anchors in two colors force repetition). This can reduce the ten-pair bound (for a noncut duplicate vertex d_C<=7, at most8 choices because exactly one duplicate). These are actual local filters before any swap search.

## Global sum of transfer ranks

For each unordered pair a,b (55 pairs), let r_ab(C0) be rank over GF(2) of C0's homogeneous Kempe equality system via KEMPE_PORT_FOREST_SINGLE_REPAIR (equivalence graph on Kempe variables). Let n1,n2 be numbers of other C with signatures of size1 and2. By KEMPE_AFFINE_COVER_CONNECTIVITY, for each pair r_ab(C0) is at most the number of potentially bad other components for that pair; otherwise there exists a simultaneous subset swap repairing C0 without any new bad C. Sum over all pairs and use signature theorem:

    sum_{a<b} r_ab(C0) <= 10 n1 + n2.

Replace ten by eight in no-repeat unique-invalid cases, or use exact per-component candidate pair counts from the fixed-color tests for a stronger inequality. This is a global finite-color capacity bound at arbitrary graph order and arbitrary block lengths: many equality ranks in one bad root component require actual other root components capable of absorbing defects across matching pairs. Unlike a count of individual recolors, this measures the rank of the entire one-pair repair space and sums across all distinct label pairs.

For an independent singleton X, every potentially bad good root must have exactly one doubled and one missing label, signature size2, uniquely assigned pair. The inequality recovers number of separated pairs <=|X|-1 from augmented Kempe chains. The path-length condition there is stronger because each bad system is a single inequality edge, allowing exact shortest paths.

Next goal: force this summed rank to beat global signature supply via actual planar layers/link cyclic structure or rank geometry. The rank could be zero for robust Kempe locks and other components may be numerous, so no universal contradiction yet.

Universal upper bound remains12.
