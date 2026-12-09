# Eight-clique overlap rigidity: isolated pairs, exact palettes, and exterior attachment bounds

9 December 2026 — Agent 4. **Proved by elementary list arguments and ordinary vertex criticality:** in any 12-critical graph of maximum degree 12 and clique number at most 8, the intersection graph of the actual K8s consists only of singletons and isolated pairs with intersection size 3 or 7. In particular no chains or cycles of overlapping K8s survive actual criticality. For both pair types we derive exterior freezing and attachment bounds; for the three-overlap type we also derive exact exterior colour transport and branching obligations. No change to the universal 9 <= chi_2 <= 12 interval. No external priority claim.

Start from TERMINAL_CONTACT_AND_FOUR_SEPARATORS (85a3ff827e1204984b5c820777cc2a479374fe48) and DIRTY_FAN_UNAVOIDABILITY (f7b903945fc505b0e8e7aac52293b6512c6f8326), with the concurrent Agent 3 CLOSED_STAR_EXTERIOR_RIGIDITY (99dc2359a0552e341b479b5f3030ee1e6b821f8b), Agent 2 KEMPE_TRANSPORT_AND_EXTERIOR_RANK, and Agent 1 latest exterior routing work. The earlier local overlap exclusions used the Cranston–Rabern join list theorem; below we rederive the needed overlaps without importing that classification. The crucial extra ingredient is that an exterior of the ACTUAL critical graph has an eleven-colouring and every proper such colouring has the necessary obstruction. No arbitrary-list choosability theorem is inferred where this quantifier is essential.

## 1. Scope and prior art

Keep one hypothetical minimum-order, then minimum-size non-11-colourable biplanar G. For this note restrict to Delta(G)<=12, so chi(G)=12, Delta=12, and omega<=8 (K9 nonbiplanar). All results through section 5 require only ordinary vertex criticality, the maximum degree and clique exclusion, not biplanarity or global minimum order. Biplanarity is used where specifically stated in section 6. The earlier imported Cranston–Rabern theorem forces at least one K8 in this regime (see DIRTY_FAN_UNAVOIDABILITY, and https://doi.org/10.1137/130929515). We do not independently reconstruct that external theorem.

Public exploratory Earth–Moon work already considers the K8/K7 hitting-set programme: https://rstation.ai/problems/earth_moon/papers/98 and https://rstation.ai/r/earth_moon/posts/154. Search-visible discussion describes the classical join-based overlap classification and reports an independent K8-hitting theorem using path/cycle reductions, rooted geometric obstructions and a linking induction; the full paper and attachment could not be opened here, and their computational premises were not independently replayed. Accordingly no priority is claimed for the overlap classification or a K8-hitting theorem. The extra elementary exterior-freezing argument below removes chains of 3-overlap pairs from actual critical graphs, which is stronger than merely classifying locally non-d1-choosable patches. We do not assert that this argument was absent from all other work.

## 2. Elementary two-clique list lemma

Let two distinct K8s have a nonempty intersection C of size h. Each common vertex is adjacent to every other vertex of the union, so degree <=12 implies 15-h<=12, hence h>=3. Write p=8-h and A,B for the two private p-sets. The induced patch R has the form K_h join (K_p + K_p with optional cross edges). For any proper colouring of J=G-R with palette P=[11], the exterior lists satisfy

    |L(c)| >= h+2p-2       for c in C,
    |L(a)| >= 6+d_cross(a) for a in A union B.

These follow from |L(v)|>=11-d_G(v)+d_R(v)>=d_R(v)-1. Every a in A has at least one non-neighbour in B, and conversely, since otherwise that vertex together with the opposite K8 would form K9.

Assume 2<=p<=5. A repeat pair is a nonedge ab across A,B with a colour in L(a) intersect L(b). Its intersection is nonempty by the palette size: |L(a) intersect L(b)|>=1+d_cross(a)+d_cross(b).

**Two-repeat lemma.** If two disjoint repeat pairs can be assigned distinct colours, all of R is colourable.

Proof: colour each pair with its assigned colour, and forbid those two colours everywhere else in A union B. The remaining private lists have size at least 4+d_cross. There are at most six remaining private vertices. If there is a system of distinct representatives, use it. Otherwise a Hall-deficient set of at least five vertices exists, so p=5 and that set has five or six vertices, with list union of size <=5. Each of its vertices has cross degree <=1, and there are at least two vertices on each side. Hence there is a cross nonedge inside the deficient set, whose two remaining lists intersect (both have size >=4 inside a union of size <=5). Assign a third repeat colour to this pair, forbid it at other sites. Four private vertices remain, each with at least three colours. If these do not admit distinct representatives, all four lists must be the same 3-set, and each of the four has cross degree zero by the original bound after three colours removed. Use a fourth repeat on any opposite pair, then assign distinct colours to the last two (each list has at least two colours). All assigned pairs are actual nonedges, their colours are distinct and all other assigned colours avoid them, so this is proper. In all cases at most 2p-2 colours are used privately. Each common vertex has at least h unused colours; colour the common clique greedily. QED.

**Cross-edge exclusion.** If any cross edge exists, choose a vertex a with positive cross degree and a non-neighbour b opposite. There is a disjoint cross nonedge: otherwise every other a' would have to use b as its only possible non-neighbour and every other b' would have to be nonadjacent to a (since each vertex has a non-neighbour). This would make a anticomplete to B, a contradiction. The pair ab has at least two available common colours and the disjoint pair at least one, so choose different ones and apply the lemma. Thus any obstruction has no cross edges.

In the cross-free case with no two-repeat assignment, every opposite pair has a singleton list intersection (since it has a disjoint opposite pair and the latter has a common colour). Its two lists must have size exactly six and their union is P. For p>=3 all these singleton intersections are the same colour c: disjoint pairs must have the same singleton, and any two pairs sharing an endpoint have a pair disjoint from both. It follows, by fixing one opposite vertex, that all A lists equal a single 6-set S, all B lists equal a 6-set T, with S intersect T={c}, S union T=P.

**Exclude h=4,5,6, i.e. p=4,3,2.** If two repeats are available, the lemma applies. Otherwise the cross-free case above applies. Use one repeat and assign distinct colours to all other private vertices, so exactly 2p-1 colours are used. For p>=3 this is possible using p-1 colours from each of the disjoint 5-sets S-{c}, T-{c}, and we can arrange to use ANY specified palette colour. For p=2 the latter statement still holds: find a private vertex with the specified colour in its list (the union is P), use the opposite pair avoiding it as the repeat, and colour the other two vertices distinctly, assigning the specified colour if it was not already used by the repeat. Their remaining lists have at least five colours. The common clique now has lists of size at least h-1. If some common list initially has size >=h+2p-1 then it retains at least h. Otherwise select a colour missing from one common list (its size h+2p-2<=10), and ensure that colour is used privately; this list retains at least h. Hall gives the common clique a colouring: any proper subset of its h vertices has union of size at least h-1, and the whole union has size at least h. Contradiction.

**Exact h=3 case.** Here p=5 and the common lists are all P, since the three common vertices have degree exactly 12, all in R. The only possible obstruction is that A,B have no cross edges, all private lists have size six and are the two sets S,T above with intersection exactly one. Conversely such lists really obstruct: the two K5s must use at least nine distinct colours altogether, leaving at most two for the shared triangle. Thus every proper J colouring of the actual critical G has precisely this form. In particular ALL thirteen vertices of R have total degree 12: private vertices have internal degree 7, and their six available colours mean their five possible exterior neighbours all exist and have distinct colours. This is an exact characterization for the actual eleven-colour lists, not a claim that all locally obstructed graphs are critical.

## 3. Three-overlap exterior freezing and isolation

Let R=C union A union B be a three-overlap pair as just proved, and J=G-R. For every proper colouring phi of J, there are disjoint 5-sets U_A,U_B and one spare colour e with

* at EVERY a in A its five exterior neighbours use exactly U_A, each once;
* at EVERY b in B its five exterior neighbours use exactly U_B, each once.

Indeed these are the complements in P of S and T. No outside vertex can meet both shores A,B, since it would have a colour belonging to both disjoint sets. There are no edges from J to the saturated common triangle C.

For z in J with r(z)=|N_G(z) intersect R|>0, say it meets A. If z can change colour alone while preserving properness in J, its new colour must be the spare e: taking another colour in U_A would repeat a colour among the five exterior neighbours of an attached a, and taking a colour in U_B would violate disjointness (the B palettes are unchanged). Moreover every vertex of A must neighbour z, or its unchanged palette would disagree with a changed A palette. Thus a recolourable z must have r(z)=5. Then d_J(z)<=7, so z has at least four permissible colours in J, including its present colour and at least three alternatives. This contradicts there being at most one alternative. Therefore every boundary site is frozen in EVERY proper colouring of J, and

    d_J(z)>=10,    r(z)<=d_G(z)-10<=2.

In particular a degree-11 exterior vertex has at most one contact to R, and a two-contact exterior site has degree exactly 12 and exterior degree exactly 10.

**Isolation theorem.** No third actual K8 can meet either member of this three-overlap pair. If it contains one shared vertex, that vertex is saturated within R, so the third clique lies wholly in R, which has exactly two K8s. Otherwise it meets one member only at private vertices. Every nonempty overlap of K8s has size >=3 by the degree bound; if a third clique has a vertex outside R, that vertex must be adjacent to at least three private vertices, contradicting the exterior contact bound. A third clique inside R is impossible as before. QED.

This eliminates every chain, cycle or branching pattern built out of three-overlap edges, not merely some bounded path lengths. It is the use of all actual exterior colourings and their freezing, not just a local d1-choosability exclusion, that does the work.

## 4. Seven-overlap: exact lists, uniqueness and core boundary freezing

Now let two K8s overlap in a K7 C. Their private vertices x,y are nonadjacent by K9 exclusion. R=K7 join E2 (K9 minus one edge). Every common vertex has internal degree 8 and hence an exterior list of size >=7, both tips have list size >=6. Their lists have a common colour c. Assign c to both tips; the seven common lists after removing c have sizes >=6. If they fail Hall (as they must), all seven are identical 6-sets after removal, hence initially identical 7-sets S containing c. If both tips have colours outside S, assign such colours (not necessarily the same) and colour the core from S. Thus the exact obstruction in every exterior colouring is:

    all seven common lists are the same 7-set S;
    at least one tip list is contained in S.

Conversely these conditions obstruct because the core necessarily uses all seven colours in S. Each common vertex has degree 12 and exactly four exterior neighbours, with a common rainbow palette U=P-S of size four. Tips may have different degrees and palettes.

### Uniqueness of a seven-overlap partner, with no imported join theorem

A third K8 meeting either member would overlap in 3 or 7, by section 2. The first alternative is impossible by isolation of the three-overlap pair. Suppose A,B,C' are distinct K8s and both B,C' intersect A in seven vertices. Their union has at most ten vertices, and at least ten since K9-e contains exactly two K8s. Their common intersection has size six or seven.

* Size seven: the union induces K7 join E3, with three pairwise nonadjacent tips (any edge between tips makes K9). The core has lists of size >=8 and tips lists >=6. Give two tips one common colour and the third any permitted colour. If only one colour is used, extend greedily. If two colours are used and the core cannot extend, Hall forces all core lists to be the same 8-set S containing both used colours. If some tip has a colour outside S, assign it and assign a common colour to the other two; each core list then retains at least seven colours. Otherwise the three tip lists are all contained in S, and their intersection has size at least 3*6-2*8=2. Give all tips a common colour. Either way extend, contradiction.
* Size six: write A=C_6 union {s,a}, B=C_6 union {s,b}, C'=C_6 union {a,c}, with distinct s,a,b,c. The nonedges ab and sc are compulsory (otherwise a K9 arises using A or C'); the edges sa,sb,ac are compulsory. The edge bc is immaterial. Each of s,a has internal degree >=8 in the union and list size >=7; each of b,c has list size >=6. Hence the nonedge pairs (s,c) and (a,b) each have at least two common colours. Give them distinct repeat colours. All six core lists have size >=8 (internal degree 9); after removing the two colours, greedily colour the core. Contradiction.

Thus both members of a seven-overlap pair have no other partners. Combined with section 3, this completes the classification: the intersection graph of all actual K8s is a matching plus isolated vertices.

### Core boundary theorem

Fix a seven-overlap pair and put J=G-R. Any exterior vertex z meeting its seven-core is frozen in every proper J colouring. Otherwise a single recolouring must change the common four-colour exterior palette at every one of the seven core vertices (because each core vertex has exactly four exterior neighbours with distinct colours). Hence z is adjacent to all seven, giving a third K8 on the core, just excluded. Consequently, whenever z meets the core,

    d_J(z)>=10,    |N(z) intersect R|<=d_G(z)-10<=2.

This bounds TOTAL contacts including tips, not just core contacts. Each of the four core exterior colours has seven incidences with the core, and each site contributes at most two, so at least four distinct exterior sites of each colour, and at least sixteen in total. The two tips are not asserted to satisfy the same exterior palette or freezing if a vertex meets only the tips.

## 5. Quantitative exterior transport for three-overlap pairs

Retain the section 3 setting and let B_A,B_B be the disjoint exterior boundary populations of the two shores, B their union (here the letter B without subscript in this section denotes the entire boundary, not the private shore). For each colour i in U_A, sum r(z) over z in B_A of colour i is exactly five: each of the five private vertices sees it once. Analogously for U_B. Each r is one or two. Therefore for each of the ten palette colours there are at least three distinct attached sites, and |B_A|,|B_B|>=15, |B|>=30. The order is at least 43 even before counting any nonboundary exterior.

**Kempe component obligations.** Every swap on a bichromatic connected component of J yields another proper exterior colouring, so the palette rigidity remains valid.
* For i in U_A and j in U_B, ALL attached sites of both colours are in a single component of J[i,j]. Indeed swapping a component with any i attachment on A changes one A palette to include j; uniformity forces every i attachment of A to be swapped. Disjointness forces j to disappear from B, so all j attachments must be swapped too. Symmetry covers starting from B. This component contains at least six distinct attached vertices, hence at least five edges.
* For i,j in the same shore palette, each private vertex's unique i- and j-neighbours lie in the same bichromatic component, since swapping just one would create a repeated colour. Every attached site has a neighbour in the other colour by exterior freezing, so there are at least three edges across the components for that colour pair.
* For i in a shore palette and j the spare, any component touching an i attachment must contain all i attachments (by uniformity) and at least one vertex of spare colour, since the sites are frozen. Thus at least three edges.

Colour pairs have disjoint edge sets. The 25 cross-shore pairs, 20 same-shore pairs and 10 spare pairs therefore force |E(J)|>=25*5+20*3+10*3=215. If G is biplanar, R has 53 edges and there are 50 boundary edges, so Euler on G gives |E(J)|<=6|V(J)|-37. Hence |V(J)|>=42 and |V(G)|>=55. This is not stronger than the existing overall critical-density order bound, but describes a single mandatory routing network.

**Branching budget.** A boundary site of r=2 has d_J=10 and exactly one neighbour of each other colour. A site of r=1 has d_J=10 or 11, so it has exactly one neighbour of each other colour except possibly one repeated neighbour colour. Consequently for a cross-shore pair every attached site has degree one or two in its mandatory bichromatic component. Among its vertices, the attached degree-one sites force branching: in a finite connected graph with ell leaves, sum_(deg>=3)(deg-2)>=ell-2 by the handshake lemma. Count only the 25 mandatory cross-shore components. Each boundary site participates in five such pairs; if its degree in one of them is two it has r=1, and that can happen in at most one pair. Because sum r(z)=50, there are exactly 2|B|-50 sites of attachment number one. Thus the total attached leaf count over the 25 pairs is at least

    5|B|-(2|B|-50)=3|B|+50.

Subtracting two per pair, the nonboundary branching excess satisfies

    sum_(25 components) sum_(z outside B) max(0,d_component(z)-2)
        >= 3|B| >= 90.

All boundary sites have degree <=2 in those components. The sum is over distinct colour-pair edge sets; it is not an assertion that the same nonboundary vertex cannot branch in multiple pairs. The bound can be useful for Agent 2's rank and routing analyses; arbitrary exterior size prevents converting it alone into a contradiction.

**Saturated boundary rigidity.** If two boundary sites z,w both have d_J=10 and are adjacent, their bichromatic component is just zw. They must meet the same shore (otherwise the cross-pair component would omit other compulsory sites). Their footprints N(z) intersect R and N(w) intersect R must be identical: swapping this isolated edge within one shore cannot change the shore palette, so the two colours must still occur once at exactly the affected private sites. More generally the graph induced by saturated boundary vertices is a disjoint union of cliques. If an induced path a-b-c exists, their colours are distinct because b has all ten other colours exactly once. Recolour both ends to the old colour of b and b to the old colour of a, keeping all other vertices fixed; this is proper, since each saturated vertex has unique occurrences of every other colour among neighbours and a,c are nonadjacent. The old colour of c then loses r(c) units from its shore weight, which was five and remains strictly between zero and five (r<=2). In any proper exterior colouring each colour has weight zero or five at each shore, contradiction. Thus no induced P3; connected components are cliques of identical footprints. These facts require actual criticality, not an assumed fixed-list obstruction.

## 6. Geometry and the reduced independent-clique-hitting problem

In the globally minimum-order biplanar setting, take a three-overlap pair R with the disjoint exterior shores above. A nonadjacent exterior pair a in B_A, b in B_B can NEVER have a biplanar identification quotient of J: every eleven-colouring of J gives them different colours, since their shore palettes are disjoint. Such a quotient, if biplanar, is smaller and colourable by minimality, producing an impossible equality. In particular they cannot both be cofacial in both residual pages, nor have a path on each actual page whose internal vertices lie entirely in R. This gives a genuine two-page condition on an entire thirteen-vertex patch, distinct from a low-only saving.

When both P[R],Q[R] are connected, if exterior sites a,b from opposite shores each have at least one contact on each page, they have paths through R on each page. Their two contacts make them saturated, so section 5 forbids adjacency. Hence their identification would contradict minimality. It follows that in this case at least one whole shore has NO mixed-page boundary site. More generally for any pair of page components of P[R],Q[R], their common exterior boundary cannot contain mixed sites from opposite shores. The conclusion is conditional on actual contacts; neither page-connectedness of R nor any common rotation is assumed.

Finally, an independent set hitting all K8s can be reduced to an independent transversal problem on disjoint candidate blocks:
* for an isolated K8, take all eight vertices as candidates;
* for a 7-overlap pair, take the common seven;
* for a 3-overlap pair, take the common three.

The last blocks can each choose a vertex without any mutual conflict or conflict with other blocks: their common vertices have all twelve neighbours in their own pair union, which is disjoint from all other K8 pair unions. The first two types have cross-degree at most five and four, respectively. There is no longer a chain/cycle composition issue. This is a reduction to a sufficient independent transversal, not a claim that every hitting set must choose these candidates, or that such a transversal necessarily exists. The reported external first-stage hitting result may supply additional tools, but we have not independently verified it. In particular the residual K7 hitting problem at maximum degree eleven is not solved.

## 7. Remaining obligation

The elementary proof independently eliminates four-, five- and six-overlap and gives stronger isolation from actual exterior criticality; it does not exclude isolated K8s, K9-e pairs or the rigid thirteen-vertex pair itself. The next mathematical target is to force an exterior recolouring or simultaneous geometric equality for the remaining candidate blocks, or exploit the structure of the second independent-set stage. A maximum-degree-12 contradiction would still leave the genuinely unbounded-degree regime. None of the statements above asserts a smaller universal Earth–Moon upper bound. No hosted jobs, no computational claims, and no external peer review.
