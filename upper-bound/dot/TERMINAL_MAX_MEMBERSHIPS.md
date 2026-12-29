# Maximal terminal membership groups: no overlap-size cap when multiplicity ≤3

29 Dec 2026, 05:31 UTC. **New unrestricted-in-overlap structural/hitting lemma.** Builds on TERMINAL_CONSTELLATION but replaces bounded pair intersection classification by a membership-count argument. It closes the reserved-colour H3 case whenever the TERMINAL membership multiplicity is at most three, irrespective of pair overlap sizes. Also yields a quantitative H4 bound on high-in-F representatives. H3 already known under BK; this gives a different route and isolates large multiplicity as the issue beyond overlap11.

Run greedy non-reserved-j colour selection of any vertex in >=2 currently unhit low 8-critical members until none exists. Every vertex of multiple terminal memberships has all three non-j precoloured colours among neighbours outside ALL its unhit members. Let M(v) be its set of unhit memberships. Consider inclusion-MAXIMAL such sets M, |M|>=2, and Z_M=intersection of vertex sets of its members. Any v in Z_M belongs to exactly M (otherwise M not maximal). Thus the Z_M are disjoint, cover the incidence of every nonisolated member by maximal membership sets, and a minimal hyperedge cover of nonisolated members has a PRIVATE member for each selected M.

For v∈Z_M with k=|M|, write U_v=union of its neighbour sets in the k members. |U_v|<=9, each member contributes >=7. Intersection has size at least 7k−(k−1)|U_v|, because every union neighbour outside the common intersection is counted at most k−1 times. Every common neighbour belongs to Z_M by maximality. Consequently:
    |Z_M|>=10−2k;
    if EVEN ONE vertex in Z_M has |U_v|<=8, then |Z_M|>=9−k.
If every v in Z_M has |U_v|=9, all are safe (exactly3 precoloured non-j neighbours outside U_v, no j neighbour and no uncoloured exterior neighbour). Otherwise call the class unsafe, even though some of its candidates may be safe. For k=2 safe class >=6, unsafe >=7. For k=3 safe >=4, unsafe >=6. These estimates do not require any pair intersection to be a clique or small.

In a selected class M, each candidate v has >=7 neighbours inside its private member and >=3 already-coloured neighbours outside that member. Therefore with ambient degree<=12 it has AT MOST TWO uncoloured neighbours outside the private member, which bounds its conflict degree to all other chosen candidate classes. Indeed a candidate of another selected M' cannot lie in the private member of M: it has exactly membership M', which would then cover that private member. Safe candidates have no adjacency to isolated member candidates, because isolated member vertices are outside the whole union membership set.

## Mixed constellation, restrict isolated to high-in-member vertices

For every isolated terminal F choose only its degree-eight-in-F vertices as j-open candidates. Each has conflict degree<=4 (ambient degree<=12 minus its 8 F neighbours). Their count is at least n8(F)>=13 at |F|>=23 by KY non-Ore: n8=2e−7n≥(5n−26)/7 (rounded up). This is where earlier finite classification and low K8/Catlin exclusion are used. The argument works whenever n8>=8 even with smaller n.

Suppose all terminal memberships have k<=3, and H is three-colourable (reserve absent colour, no j-blocked vertices). Choose minimal hyperedge cover, use all Z_M candidates, and above isolated choices. Let a unsafe classes (>=6 candidates), b safe classes (>=4), i isolated classes (>=13). Every small-class candidate conflict degree<=2, isolated<=4, no edges safe-to-isolated.

Apply Graf–Haxell star constellation to a witness collection, same letters. Leaves occupy m−1 distinct classes, degree sum <=2(a+b)+4i−2. Centres of degree4 in isolated parts need distinct associated leaf in unsafe or isolated class (no safe adjacency), so at most a+i isolated centres. All others degree<=2, giving centre sum <=2(m−1)+2(a+i). Total domination capacity:
    6a+4b+8i−4.
Candidate count >=6a+4b+13i, impossible. Thus independent reserved transversal hits all remaining members; combined with greedy non-j gives 11-colouring.

**All-order restricted theorem:** with H three-colourable, if this terminal greedy process leaves an obstruction, some vertex has >=4 unhit memberships. This is valid for arbitrarily large pair intersections. It is NOT an assertion that multiplicity>=4 always happens, or that H4 is solved.

For H4, same proof with T_j distinct low neighbours of high class j: disjoint candidate sets lose at most T_j vertices in total (safe lose zero). Any constellation witness with i>=1 needs
    T_j >= (n8_min−8)i+4,
currently >=9, or >=14 if all isolated members order>=30 (then n8_min>=18). If i=0 and each unsafe j-open class >=4, ordinary Haxell gives IT. Thus T_j <= n8_min−5 plus adequate unsafe open sets suffices. This is not competitive with earlier T48 bounded-overlap proof, but applies to unbounded overlaps with multiplicity<=3. The earlier constellation using all isolated candidates instead gives stronger budget when all unsafe parts size>=7.

Next: terminal maximal membership k>=4. Safe class lower bound 10−2k is too small, unsafe 9−k; e.g. k4 safe size2, each of 8 noncommon neighbours then appears in exactly three of four memberships. Need exploit this tight combinatorial structure, or use different hyperedge-cover classes. Earlier DOUBLE_TRIPLE_STRUCTURE and PRECOLOUR_MULTI_MEMBER_SEEDS studied special smaller overlaps. No universal upper-bound improvement.
