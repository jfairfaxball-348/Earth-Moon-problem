# Termination of moving NONCLIQUE bad components in a 7+2+2 partition

30 Dec 2026. **New all-order structural pruning for every H4-colorable original high graph.** Adapt the Catlin/Rabern partition-shuffling proof to fixed high precolors and actual degree-list bad components. Prior art: Landon Rabern, [A note on vertex partitions](https://landon.github.io/graphdata/Papers/partition_note.pdf), especially its height-function return argument; [Partitioning and coloring graphs with degree constraints](https://landon.github.io/graphdata/Papers/partitioning_coloring.pdf). Our fixed-high, degree-list variant is proved below rather than assuming the published theorem applies (original high degrees unbounded). No-low-K8 needed for high-free7 side goodness. This is an actual terminating arbitrary-length argument, but eliminates only NONCLIQUE obstructions.

## 1. Setting and objectives

Fix 4-coloring of all original highs. Split the labels 7+2+2, call A the high-free7 side and B,C the two small sides (two of the fixed high colors each). Minimize multi-palette Lovasz potential Phi=sum_i(e(P_i)-r_i|L intersect P_i|). Every low degree in its own full side <=r_i and its actual list after precolored high neighbors has size>=its degree in its own low component. A always 7colorable by Brooks/no-low-K8.

Subject to minimum Phi, FIRST minimize b = total number of bad low components, THEN h = number of bad **nonclique** connected low components over B,C, and finally c = total number of connected LOW components over all three sides (fixed highs not counted). We ignore bad CLIQUES in h but count them in b. Claim h=0. (The same proof works without the b tie-break; including it makes the conclusion stronger.)

Assume h>0. For any vertex x of a bad nonclique component D in B or C, it is saturated in own side. All its other palette excesses nonnegative; sum excess 0 or1. A zero switch into A would remove D (all D−x components become colorable by surplus) and cannot create any bad in A, contradicting minimum b (and h). Thus x must be original d12 with unique excess1 in A; it can always switch at zero cost into the OPPOSITE SMALL palette. No assumption on components containing original high vertices; high labels stay put.

Choose x noncut in D, which is possible in any connected graph. Removing x leaves a single connected good component D−x (nonempty since nonclique). The opposite small-side low neighbors must belong to previously GOOD components, because at a Phi minimum a zero switch cannot increase any already-saturated low neighbor above its cap. Any bad component consists entirely of saturated vertices. Adding x merges its touched components into at most one new low component. To preserve minimal b,h that new component MUST be bad nonclique; thus it has at least one touched component. Since source removal doesn't change number of low components, if x touched >=2 low components in destination it would strictly decrease c while preserving Phi,b,h. Therefore it touches EXACTLY ONE connected good low component, and the new bad component has x noncut.

In a nonclique Gallai tree, for any noncut x there exists a noncut vertex y nonadjacent to x. For one block (odd cycle length>=5), this is immediate. For multiple blocks, x is private to one block and a private vertex of another leaf block can be chosen nonadjacent. (In the actual p2 case, bad noncliques are paths of length>=2 or odd cycles >=5, so the fact is elementary: choose opposite path end or nonadjacent cycle vertex.)

## 2. Alternating sequence

Starting with A_1 bad nonclique low component in one small side i_1, choose noncut mover x_1. At every step t let P_t be partition just before move, A_t the current marked bad nonclique low component in side i_t, x_t its noncut mover. Switch x_t to the opposite small side at zero cost. Let B_t=A_t−x_t, the connected leftover good component. The new A_{t+1}=D_t+x_t where D_t is exactly one previously good connected low component in opposite small side. Choose x_{t+1} noncut in A_{t+1} and nonadjacent to x_t. Then x_{t+1} belongs to D_t. All partitions remain minimum Phi,b,h,c. The palette sequence strictly alternates.

Until some destination D_t is an earlier leftover B_s (s<t), each step visits a fresh original connected low component. This follows inductively: outside the marked A_t, components consist of earlier leftovers (each still in its own part) plus untouched original components. Moves neither split the source nor merge multiple destination components. Since finite graph has finitely many original components, a first return D_t=B_s MUST occur. This avoids an unjustified 'the wandering must end' assumption.

## 3. First return contradiction

At P_s, A_s=B_s+x_s in small side i. At P_t, D_t=B_s is destination, and x_t is in opposite small side j. The two distinct moves x_s and x_t both give bad nonclique components B_s+x in the SAME side i, with same fixed high neighbors/colors for B_s.

For each z in B_s, compare its total degree to B_s plus same-side high set (no other low neighbors in that part). Since B_s+x is bad, z has saturated degree r_i there. Therefore its deficit within B_s+highs is exactly1 iff z adjacent x, else0. Thus x_s and x_t have EXACTLY THE SAME nonempty neighbor set in B_s. Choose common low z.

We now construct another Phi minimum from P_s where x_s remains in i and x_t enters i, forcing z above cap. Define X={x_l: s<l<t and i_l=i}; these are movers out of i between departure and first return, all from fresh original components distinct from A_s. They form an independent set at P_s (different connected low components of same part, after accounting for the carried marker x_{l-1}, which is nonadjacent to x_l).

For each x_l in X:
- its own i-degree at P_s equals r_i: it was saturated in A_l at move time and not adjacent to the immediately preceding inserted marker x_{l-1}; its original untouched component and fixed highs otherwise unchanged.
- its j-degree at P_s is at most r_j. At P_l its j-degree is exactly r_j (zero move). Any vertices that left j for i between s and l are sitting in prior leftover low components in i at P_l, or the immediately preceding marker x_{l-1}; x_l is nonadjacent to all (different current components, or choice of marker nonadjacency). Removing such vertices from j could not lower its j-degree. Insertions into j can only increase it. Hence d_j(P_s)<=d_j(P_l)=r_j.
- global Phi minimum forces d_j(P_s)>=r_j because own i-degree saturated; equality. Independent X can all move i->j at zero cost from P_s, since no mutual edges affect their degrees. Let P* be resulting minimum.

At P_s, x_t is in a fresh originally untouched component of j (as t's marked component came from an untouched destination at step t−1), and its j-degree equals r_j because it is nonadjacent to marker x_{t-1}. This remains true at P* since x_t is not adjacent any moved X: otherwise its j-degree would exceed r_j at P*, already contradicting global minimum.

Also x_t is NONADJACENT to x_s: because of strict alternation they are in the same side j at P_t, either in two distinct current connected low components (x_s is in leftover B_{s+1}), or t=s+1 and the stipulated mover/marker nonadjacency applies. At P_t the i-neighbors of x_t consist of its neighbors in B_s and fixed highs of i, and total exactly r_i. All intermediate inserted movers into i remain in other low components (no earlier return), hence none adjacent x_t, else destination would touch more than B_s. The only original i vertices removed since P_s are x_s and X. With X moved out in P*, and x_s nonadjacent x_t, its i-degree at P* is exactly the same r_i as at P_t. So moving x_t j->i at P* costs zero, producing another Phi minimum.

But z in B_s now has both x_s and x_t as same-side neighbors, whereas z was saturated already in A_s at P_s and none of X belonged to its component. Thus total same-side degree of low z is at least r_i+1, impossible at global Phi minimum. CONTRADICTION. This finishes arbitrary-length termination.

## 4. Consequence and limitations

There exists a minimum-Phi/minimum-b partition with ONLY CLIQUE bad low components in both small palettes (and A always good). At palette size2, these cliques are:
- isolated low 1 vertex with two high neighbors of the two distinct labels;
- K2 low component where each endpoint has one same-side high neighbor, both those high labels equal (each singleton list same);
- K3 all-low component with no same-palette high neighbor, ordinary triangle.

This conclusion eliminates long odd cycles and multi-block Gallai paths simultaneously for the fixed-small-palette obstruction system at all graph orders. It does not prove that all CLIQUE defects can be removed, and does not imply that the combined four-palette induced component is a clique. In particular an actual 4-list Gallai lock can have only small clique defects after a palette split.

Possible follow-up: choose height counting bad cliques with >=2 nonadjacent candidates supplied by extra high-label flexibility or a larger reservoir (multiple possible nonadjacent swapping vertices). The precise first-return proof breaks for a clique with no nonadjacent noncut mover; that is now the narrow obstruction. Arbitrary high H not 4-colorable remains open. Upper bound stays12.
