# Six common degree-eight candidates with a universal high candidate is impossible

30 Dec 2026. Analytical adaptation of the repository's [eight-omission pairing method](../eight-colours/EIGHT.md) to seven colors with EXACTLY SIX common degree8 candidates and a universal vertex among them. K maxdegree8, chi8, no K8; J all common single-deletion candidates; M=degree8(J), |M|=6; L=degree7(J). This is arbitrary-order; no finite-order search. Applies to no-old-overload board intersection when m=6, since then all its high candidates lie in N[v].

## 1. Local lemmas and budget

All L neighbors lie in J, every L component C a Gallai tree (critical witness contains J and all degree7 edges). Freeze proper7coloring W=K−J; M lists at least5 (d_J>=6). Let Q=complement K[M], f=e(Q), with an isolate (universal high). Total L-contact budget

    sum_C e(C,M) <= 8*6−2e(K[M]) =18+2f<=38.
    b(C)=7+sum_blocks (7(|B|−1)−2e(B)).

Clique block adds t vertices, contribution t(6−t); odd cycle length l>=5 contributes5l−7.

If a component fails after coloring M, its lists are exact degrees, and the exterior colors at each private vertex of a leaf block (or single block) are distinct and form the same palette. For a partial M site z touching some but not all such private set L_B, write a_z=d_C(z). In EVERY proper7coloring K−C, z cannot change color alone (would break identical palette or create repetition, permitting C). Such coloring exists since a vertex of C lies in J. Thus a_z<=2 (if >=3, outside degree<=5, has spare). If a_z=2 then it misses every M site w with a_w>=3: z frozen sees all six other colors, and any adjacent w with spare could free z's unique forbidden color. These are the local lemmas from EIGHT.md adapted to q7, proved by the same direct list argument.

All-full leaf clique with t>=3 private vertices impossible: R=cut c plus 7−t common full sites, |R|=8−t. Freeze proper coloring K−L_B outside R. R must rainbow; lists >=t−1+d_R(z) and one more at low cut c. Since strict surplus, any independent equal-color pair extends greedily before L_B. Hence independent-set lists pairwise disjoint. Cut c has another block so misses some full site. Extend this nonedge to dominating independent I, sum lists >=|R|+(t−2)|I|+1>=t+5>7. Single clique size s>=4 all-full: R of 8−s common exterior sites has nonedge (no K8), lists >=s−1+d_R, sum over dominating independent set >=8−s+2(s−2)=s+4>7. Contradiction.

## 2. Q has two disjoint missing pairs

For any size2 matching of Q, color each pair alike, other two M sites singleton, four distinct labels across groups. Pair common lists>=3, color pairs first; singleton lists>=5, greedy. Bad C min internal degree>=3 (otherwise vertex sees >=5 M sites but <=4 distinct labels, surplus). All-full exclusions force partial groups on leaf cliques t>=3 or single clique s>=4. Each partial pair partitions private set into two contact sets of size<=2, so leaves t3/4 and single clique K4 only. Single K4 contact cost16, multiblock at least two leaves cost>=7+8+8=23. Budget38 permits at most2 singles OR1 multi (23+16>38).

Uniform over all size2 matchings. For fixed relevant C choose one leaf (or single K4) requiring r exterior labels, r=7−t=3/4 or r=4. In any failure, number j of partial pairs fixed by size r+j of attached sites; j=1 or2. A partial site z seeing two private vertices exists and can be fixed by contact pattern. It misses all r−j full sites (a_full>=3). Replace its matching pair by zw for a full site w not in other pair. Creates repeat at private vertex, repairs C. Images distinct across failures: identify z pair and retain other; if j1 original partner sole other partial site, if j2 retained pair accounts for two of four partial sites, determines partner. For j1 other pair uses <=1 full site (two already repeat); for j2 none. At least r−2 images/failure, fraction <=1/(r−1), <=1/3 for singles, <=1/2 multi. Sum over possible bad components <1. Some matching colors all C, contradiction.

## 3. Q matching number<=1

Then Q empty, triangle, or star. Empty impossible by BOARD_COMMON_HIGH_CLIQUE_WITH_LOW_FORBIDDEN (M clique6 plus low common vertices).

### Triangle

Color triple (common list>=1), three singleton sites distinct: four groups. Bad C min internal degree>=3. Single clique s>=4 requires partial triple, covers s<=6, has double site and another full site (r=8−s>=2); all triple sites adjacent to singleton sites, contradiction partial-double lemma. For multiblock, leaf clique t>=3; all-full excluded. t4/5 requires double site and full singleton (r=7−t>=2), impossible. t6 uses all triple sites double, exhausting all their C contacts, so another leaf cannot use partial group (all-full forbidden). Thus all leaves t3. Partial triple must use three single contacts (any double with full forbidden); full other3 sites. Two such leaves give partial site a_z=2 and full singleton a>=6 adjacent, contradiction.

### Star with center z

Other five M sites clique, each has <=4 L contacts. f<=4 (universal M vertex), budget<=26. Use any missing pair from star, five labels. Bad C min internal degree>=2.

Single long odd cycle needs five full sites each seeing >=5 vertices (partial pair covers<=4); impossible by cap4 outside z. Single clique s>=5 can't use partial and all-full excluded. Single K4 partial requires both doubles plus three full sites, noncenter double sees full singleton, impossible. Single K3 r5 partial pair needs double+single and four full sites. Double must center z (else adjacency to full noncenter), needing misses to four full plus partner => f>=5, impossible. Thus single K3 only full five-set; includes z (otherwise K8), and at most one failing partner (outside set).

Multiblock: longer odd-cycle leaf contributes >=18, other leaf at least5 unless K7 with t6, which cannot partial and all-full excluded. Thus b>=7+18+5>26, impossible. Leaf clique t>=3 requires partial pair, t<=4, double site must z because full singleton other sites adjacent noncenter. Two leaves t>=3 impossible (z would need >=4 contacts). If one such and other leaf t2, the latter either uses full five-set (must omit z because z already double; then all other five sites have 2 contacts in this leaf, so partner site partial on former leaf has >=3 C contacts, impossible), or uses partial pair with both single contacts and four full (then z also partial on this leaf, exceeds2 C contacts). Thus all leaves t2. Two leaves cost >=7+8+8=23, budget26 => exactly2 leaves and no other positive contributions, only possible zero blocks K7. K7 cannot meet another K7 or triangle leaf (low cut degree>7), so C consists two triangles sharing cutvertex. A partial pair on any leaf specifies unique failing pair; a full five-set including z permits at most1 failing partner. If both full sets omit z, all other five sites exhausted 4 contacts on privates; cutvertex requires3 M contacts, only z available, impossible. Thus at most one failing pair for this component.

Budget26 allows at most1 single triangle (cost15) or1 multi (>=23), not both. If f>=2 choose pair avoiding sole failing choice. If f=1, budget20 excludes multi; single triangle full five-set must contain unique missing pair by K8 exclusion, so that pair repairs. Contradiction.

## 4. Consequence

In no-old-overload common intersection all degree8 J vertices in N[v], v universal, so m>=6 by BOARD_SIX_REACHABLE_HIGH_CANDIDATES and m=6 forbidden here ⇒ >=7 COMMON degree8 candidates in that branch. M clique case then J=M=K7 by preceding theorem. m7..9 nonclique and old-overload intersection remain. All statements at arbitrary graph order. Universal bound remains12.
