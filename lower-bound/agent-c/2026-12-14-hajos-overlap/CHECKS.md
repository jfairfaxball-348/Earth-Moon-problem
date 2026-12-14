# Exhaustion, checks and certificates

This is the computational part of [the four-join theorem](README.md). The starting reduction is [the previous exhaustive domain](../2026-12-14-hajos-last-two/CHECKS.md), merged at `3315699693d33b313e9d2326835f1065e61717d0`. Its partial sample is used only for already verified residuals. The argument below includes all orders 10 through 27.

## Projected data

Use the notation of [the theorem](README.md). At a join, take disjoint copies and identify equal labels after making the ordinary join. This is legal if each side injects separately and the root and two tails are distinct. By [substitution](../2026-12-13-hajos-leaf/README.md#projection-and-missing-marks), a restored mark or a shorter constructible subgraph would contradict resistance through three joins. In particular no mark cut anywhere is an edge of $H$. This is checked on the full projection, including the original two missing pairs $01,02$.

The full $F_t$ has cliques on $\{0,1,3,\ldots,10\}$ and $\{0,2\}\cup\{3,\ldots,2+t\}\cup\{11,\ldots,18-t\}$, with empty ranges allowed. Omit $01,02$, add $12$, and take $0\le t\le7$. At the next three joins the old tails satisfy $d\notin Y$, $b\notin V$, $a\notin Z$. We require $xb$ in $F_t$ or $(x,b)=(d,\ell)$ by [reordering](../2026-12-13-hajos-leaf/README.md#the-remaining-chain). The three distinct losses $xb,f,e$ are edges of $U$, $f\ne bc$, and $e$ lies on $Z$ and avoids $r,s,a$. The pair $xc$ cannot already be in $U$, since that restores the entire leaf $V$ in $A$ and shortens the construction, even if $xc=f$. Similarly $rs$ is absent from $A$. The two leaf marks may coincide. The terminal bridge $as$ survives, but $bc=e$ is allowed.

There is **no assumption of restorability** of either $f$ or $e$ in $L=U-\{xb,f,e\}$. We include both role assignments of the disjoint losses, and both directions of each directed edge. At least one of $f,e$ must be in $V$ or a nine-clique survives in $G$. If just one occurs it must be disjoint from $xc$. When $f$ is absent from $V$, both frames have gap $e$. When both edges occur in $V$ we allow three losses there.

## Why choosing site sets suffices

Write $d(B)=6|B|-12-|E(B)|$. Suppose we add a ten-clique with one missing mark, absent also in the base graph $B$, plus a bridge to an old tail outside the clique. Let $O$ be the old sites of the clique, $j=|O|$, and $M_B(O)=\binom j2-|E(B[O])|$. The exact **decrease** in $d$ is
$$
C=p(j)+M_B(O)+\mathbf1_{\text{bridge absent from }B},
\qquad p(j)=44-\binom j2-6(10-j).
$$
There are $44$ cut clique edges and exactly $|E(B[O])|$ duplicates. The bridge cannot duplicate a clique edge. At $j=10$ the mark supplies at least one missing pair, cancelling $p(10)=-1$. Thus the minimum costs for $j=6,7,8,9,10$ are bounded below by $5,5,4,2,0$, respectively.

In construction order, charge against $U$ with $xb$ **still present**, then against $A$ with $f$ still present. Neither marked edge can be duplicated by its new clique or bridge. Cutting the marks and deleting $e$ gains three units in all. Thus $d(G)=d(U)+3-C_V-C_Z$. This bookkeeping also handles $bc=e$ because $e$ is in $U$.

For the main traversal put
$$
 B=U-xb,\qquad R=B\cup(Z-rs)\cup\{as\}.
$$
Compute with both $f,e$ temporarily present. Since $H+f=R\cup(V-xc)\cup\{bc\}$, the **same exact identity** applies, now with costs computed against $B,R$ in that order. In particular if $V$ supplies $f$ again, it is a duplicate for the price and both contributions disappear when $f$ is removed. The reverse traversal is an edge-set identity. It does not require that the two original joins commute.

Set $j=|Z\cap U|$, $w=|V\cap(U\cup Z)|$. Then
$$
 j+w=k+h,\qquad k\le w\le10,\qquad 6\le k+h-10\le j\le h.
$$
The identity for $N$ becomes $N=n+20-j-w$. For both traversals, first choose old sites. Use one block of consecutive new labels for all remaining sites of a clique. At most four new labels are allocated in total. When placing the second clique every previously allocated site is available, including those introduced by the first.

## Prefix enumeration and symmetry

[overlap.cpp](overlap.cpp) and [prefix.hpp](prefix.hpp) use the graph primitives in [three.cpp](../2026-12-13-hajos-parents/three.cpp) and [four.cpp](../2026-12-13-hajos-four/four.cpp). The [common checks](../2026-12-14-hajos-35/CHECKS.md#common-routines) and references there specify the inherited exclusions.

* Generate $U$ using every oriented $ud$, each eligible old or fresh $\ell$, a subset of up to eight further old sites for $Y$ and fresh labels for the rest. A ten-clique or a one-join graph in $U$ shortens it. Require the first two marks absent, $n\le26$ and enough slack after three losses.
* Cache full graphs $U$ and separately directed markings $(U,x,b)$. Colour refinement only chooses the label order. To skip, require identical full graph6 in that order, with the two marked positions first in the directed case. Check every adjacency and bijectivity of the permutation. A cache miss can repeat work harmlessly. A cache hit preserves all continuations because one may attach them to the earlier construction of the same full graph. In a hypothetical success every genuine representation satisfies the reordering restrictions.
* Enumerate three distinct edges in increasing lexicographic order of their sorted ends. Each nine-clique of $U$ missed by the first two edges must contain both ends of the third. The three losses contain a disjoint pair. At least one hits $F_t$, since otherwise $F_t-ud$ survives. Test the surviving graph once before assigning roles. Try all three choices of $xb$, both choices of $f$ from the other two and both orientations of $xb,f$, with $e$ unordered.
* A twin transposition preserves every adjacency. At the first occurrence of a vertex of a twin class, take the least unused member. A lexicographically least sorted list in its orbit satisfies this rule, since swapping with a smaller unused member would improve the first affected edge or an earlier position after re-sorting. For unordered site subsets choose a count per available class, excluding fixed sites. Having chosen the subset, one representative of each remaining twin class in the subset is enough for a terminal. Inserted fresh sites are interchangeable before any later marks. These symmetries need only preserve the graph being extended and the outstanding labels. The earlier decomposition can remain fixed. In particular exchanging twins in $R$ fixes the marked sites and all newly introduced sites, so it preserves $k,h$ and the union up to relabelling. It need not preserve a particular witness for that union.

The [orbit audit](audit.hpp) tries all ordered marks and additional terminals of $F_t$ and verifies each twin transposition on every adjacency. After normalising these terminals it visits 5,431,414 subsets directly and compares the entire set of 13,289 admissible seed descriptions with the inherited generator before the final prefix filters.

For each retained $U$, the audit also counts labelled triples **without symmetry**, generating its nine-cliques in descending order. Compare before any test depending on $F_t$, on the domain of triples hitting all nine-cliques and having a disjoint pair. For the reduced traversal give each used vertex its twin class and three incidence bits. Sort this multiset and minimise over all six edge permutations. The resulting key is complete for the action of independent twin permutations on unordered triples. The orbit size is the product of falling factorials for assigning distinct members of each class, divided by factorials for repeated identical incidence patterns and by the number of edge orders attaining the minimum. Each repeated pattern can occur at most twice since it uses a common edge. Summing **once per key** gives the raw count on each graph. Totals are 2,665,025 orbits and **154,894,098** labelled triples.

## Checks on the pieces

Use the [one-hinge](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md), [two-root](../2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex), [five-contact](../2026-12-13-hajos-parents/FRAME.md), [frame-star](../2026-12-13-hajos-four/STARS.md) and [exterior identification](../2026-12-13-hajos-four/README.md#reduction-and-a-further-use-of-sealing) results. A support seals a pair if restoring the pair makes it nonbiplanar. This includes a nine-clique missing that pair and either loss in a twice-cut constructible graph through three joins. Two seals of the same pair need four common sites. Seals of incident pairs with adjacent opposite tips need three. A frame and a nine-site seal of one of its gaps need five.

On $L$ use the nine-clique test above, split terminals, seven-cliques with three common neighbours, small seals and frames. When exactly one loss besides $ud$ hits $F_t$, insert both seals there. At $n=25,26$ put in all three seals on $U$ since [two losses require at least four identifications](../2026-12-14-hajos-35/README.md#framework). On the exterior of each seal identify its tips, retaining one additional support site in turn, and test the resulting graphs for capacity and local obstructions. No such contraction is assumed valid with the whole support retained.

In reverse order, require $Z$ to contain $r$ and both ends of $e$, omitting $a$. Charge missing old pairs when the second end is chosen. Try $s$ outside $e$ and nonadjacent to $r$ in $B$, including a fresh $s$ when possible. Every left seal of $e$ must meet both $Z-r$ and $Z-s$ in four sites, and $Z$ in five for a nine-site seal. A seal of $f$ needs three contacts with $Z$ across the bridge. A clique cannot restore another sealed pair or a forbidden mark. Check $R-\{f,e\}$ locally. It has the two seals $xb,e$ on the sites of
$$
P=(U-f)\cup(Z-rs)\cup\{as\},
$$
since $f$ is in $U$, and both $xb,e$ occur in $P$. If $as$ restores $xb$ the final mark check excludes it in any event.

Choose $V$ containing $x$, omitting $b$, first with $f$ in $V$, then with $f$ absent and $e$ present. In the latter case require $|V\cap Z|\ge8$. Try $c$ nonadjacent to $x$ in $R$ or fresh. Check both bridges, all restored marks, local tests and seals in the actual union. Besides those already recorded there are seals of $f,e$ on $A$ and of $xc,e$ on the sites of
$$
Q=(V-f)\cup(Z-rs)\cup\{as\}
$$
when $f$ occurs in $V$, or on $V$ alone otherwise. Apply the exterior tests again. A ten-clique or one-join subgraph of $H$ would already contradict the earlier theorem.

[forward.hpp](forward.hpp) starts with $V$ instead. It enumerates how many sites to omit per class, using the **largest** available labels. It checks the induced edge count with the upper bound that all pairs involving still-needed sites may occur. It builds $A$, tests $A-\{f,e\}$ and its seals, then chooses $Z$ on $A$ and assembles $H$ before deleting $e$. It uses the full union for the final capacity and mark tests. This cross-check shares the prefix and obstruction routines. The enumeration of the last two cliques and their order of insertion differ.

## Coverage

The prefix filters leave 9,624 seed records and the full-graph cache retains 2,714. Of 116,961 oriented markings considered in the second cache, 111,654 are retained. The sorted generator tests 2,860,693 triples after the first $F_t$ hit test, counting possible repeats within orbits. There are 587,132 after the local and exterior checks, yielding 8,355,920 assignments of roles. The main traversal builds 5,081,959 first pieces and keeps 980,841 for the second clique. The forward audit builds 25,607,220 and keeps 2,520,608.

[coverage.csv](coverage.csv) gives every cell by $N,k,h$ for both runs, including zeros. The following table sums over $N$. Priced counts reach final assembly within the edge budget, after the traversal's early tests. Basic counts pass the mark, nine-clique and split-terminal tests. Residuals pass all graph filters. Counts refer to representatives at those stages.

| $k$ | $h$ | Reverse priced | Reverse basic | Forward priced | Forward basic | Residuals in each |
|---:|---:|---:|---:|---:|---:|---:|
|6|10|8,240|2,148|8,752|2,599|1|
|7|9|2,702|872|8,785|1,449|0|
|7|10|12,972|3,765|16,127|3,187|3|
|8|9|15,153|5,617|49,994|7,480|0|
|8|10|35,220|16,678|85,098|15,489|37|
|9|7|584|366|8,938|659|0|
|9|8|7,297|4,641|29,481|4,300|8|
|9|9|32,082|18,668|119,485|20,867|104|
|9|10|59,409|32,676|155,079|32,675|898|
|10|6|897|874|32,551|10,504|0|
|10|7|1,157|1,122|25,056|7,101|0|
|10|8|8,904|7,112|60,501|16,202|0|
|10|9|28,956|20,129|173,985|31,696|439|
|10|10|42,496|27,330|190,718|31,649|2,178|
|**Total**||**256,069**|**141,998**|**964,550**|**185,857**|**3,668**|

The two priced columns include 56 and 636 instances of $bc=e$ respectively. None reached the final list. No $b$ or $c$ exclusion based on survival of that bridge is used. The 3,668 records include 610 with $f$ in $V$, 3,450 with $e$ in $V$, and 1,111 with $V=Z$. The two runs agree by order, ordered overlaps, type and multiplicity. Exactly 2,725 output lines are literally common with multiplicity. The rest require relabelling.

| Order | Rows | Types at deficit 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|---:|
|17|490|29|0|0|0|
|19|1,605|4|80|0|0|
|20|61|16|0|0|0|
|21|55|14|0|0|0|
|22|251|67|13|0|0|
|23|29|0|0|5|6|
|24|941|93|77|0|0|
|26|228|21|0|0|0|
|27|8|0|4|0|0|

Other orders have zero rows. Using the previous ordered triple generator as an additional comparison at $N=27$ gives six records representing the same four types. On prefixes through order 19 the earlier generator gives 5,864 records. These exploratory counts are separate from the proof. The orbit audit and both full runs above are the primary coverage checks.

## Excluding the residuals

[residuals.txt](residuals.txt) is sorted in byte order. After graph6 the fields are
$$
 x,\ b,\ r,\ a,\ e,\ V,\ Z,\ c,\ s,\ k,\ h,\ t,\ u,\ d,\ \ell,\ Y .
$$
Sets and $e$ are decimal masks with bit zero for label zero. [certify.py](certify.py) uses [the earlier reconstruction](../2026-12-14-hajos-last-two/proof.py) on each row, checking all joins, edge sets, holes and overlap counts. Its isomorphism routine lifts the permutation of the graph on twin classes and checks every original edge. [crosscheck.py](crosscheck.py) independently works on the full graphs and checks equality of all mapped neighbourhoods, including an explicit bijection check. For the second traversal it requires equality of the entire counter indexed by order, both overlaps and graph class. No colour or graph signature is accepted as a proof of isomorphism.

All 83 types of the [old sample](../2026-12-14-hajos-last-two/sample.txt) appear again. Replay those proofs directly. For the other 346 use the following strategies.

| Checked reason | Types | New DRAT traces |
|---|---:|---:|
| [Frame contact deficit](../2026-12-13-hajos-leaf/DEFICIT.md) at deficit 0 or 1 | 68 | 0 |
| [Locked bridge](../2026-12-13-hajos-four/CONTACTS.md) at deficit 2 | 3 | 0 |
| Exterior cuts | 94 | 94 |
| Cuts and connectivity after deleting two sites | 2 | 2 |
| Cuts and triangular faces | 170 | 170 |
| Cuts, faces and connectivity | 3 | 3 |
| Both choices at a locked bridge, deficit 3 | 6 | 12 |
| **Total** | **346** | **281** |

The strategies in the script are indexed by zero-based row numbers. For each structural case it checks the hypotheses on the actual graph. For each formula it regenerates DIMACS, checks the digest and verifies the proof. The archived [new proofs](overlap.drat.json.gz) and [reused proofs](../2026-12-14-hajos-last-two/sample.drat.json.gz) require exact sets of names.

* **Seals and cuts.** As in [the previous proof](../2026-12-14-hajos-last-two/CHECKS.md#checking-the-24-residual-rows), use literal nine-site seals and the full graphs $F_t,U,A,P,Q$ when applicable and missing exactly two edges. An exterior path between sealed tips on either layer would restore their edge by contraction. The cut variables put the tips on opposite sides and forbid a crossing edge of that layer.
* **Faces.** Use [the necessary formulas](../2026-12-13-hajos-parents/README.md#necessary-formulas). At deficit zero both layers triangulate. At one, completing the deficient layer and removing the added edge leaves a quadrilateral. Each triangular face selected must be monochromatic, and every edge has two incidences except for the four single losses in the deficient layer. The relaxed clauses allow at most four such losses, paired at their vertices. Degrees in each layer are at least three or two, respectively. Layer exchange and sorting within twin classes fix symmetries. The sealed supports are necessary for every biplanar split, including one obtained after such a permutation.
* **Connectivity.** At Euler equality each layer remains connected after deleting any pair. To require connectivity on a given set, eliminate vertices successively. Require each eliminated vertex to have a remaining neighbour. A new adjacency between two survivors may only use an existing edge or both edges to the eliminated vertex. Any connected graph permits these choices by completing the remaining neighbours to a clique at each step. Rows 22 and 2269 use the two highest-degree sites as the removed pair. Row 54 adds both connectivity tests to the face formula. Rows 252 and 440 do so for all pairs of the five highest-degree sites, breaking ties by label. These tests matter. For example, the face relaxation alone has a model on row 54 with layer sizes 51 and 39 on 17 vertices.
* **Four contacts.** For the nine designated locked cases, relabel so the frame has gaps $02$ and $11\,12$, private sites 11 through 16, hinges 3 and 4, and bridge $0\,17$ to a site with $2\,17$ sealed off tip 0 and the private six. The hypotheses of [the four-contact lemma](../2026-12-13-hajos-four/CONTACTS.md) imply deficit three. At equality, use the bridge layer as positive and branch on which of 0 and 2 may have negative exterior edges. The other tip uses only positive exterior edges. Each tip has a positive hinge edge. All edges outside the triangle on the chosen tip and hinges have two selected triangle incidences with the layer conditions of that lemma. All vertices outside the four contacts have degree at least three in both layers. For row 2462 with tip 2 chosen, use two further consequences. The positive layer off the hinges separates 0 from 2, and the [negative exterior together with 2 is connected](../2026-12-13-hajos-leaf/DEFICIT.md#an-extra-constraint-when-there-is-a-locked-bridge). Both are explicitly imposed. The relabelling is bijective. The tip, hinge and bridge labels stay fixed under the twin ordering, and no private vertex can be a twin of an exterior vertex because of its private neighbours. The cone check used in the four-contact lemma is included in the replay.

Exploratory conflict limits and satisfiable relaxations were never treated as exclusions. The completed replay has no unresolved rows. The independent solver ledger at the base of this work had 1,469 entries. All 71 inputs of matching order and size were compared, with no isomorphic hit. The ledger is unnecessary for the proof.

## Replay

Use a C++20 compiler, Python 3.12 or later, NetworkX 3.5 or 3.7 and [drat-trim](https://github.com/marijnheule/drat-trim) with the earlier directories in place. Enable assertions in both languages. No SAT solver is needed to check the archive. Run in this directory with DRAT_TRIM set to the executable path.

~~~sh
set -eu
work=$(mktemp -d)
g++ -std=c++20 -O3 overlap.cpp -o "$work/reverse"
g++ -std=c++20 -O3 -DFORWARD overlap.cpp -o "$work/forward"
g++ -std=c++20 -O3 -DAUDIT_ORBITS overlap.cpp -o "$work/orbits"
"$work/orbits" 10 27
"$work/reverse" 10 27 > "$work/r" 2> "$work/rc"
"$work/forward" 10 27 > "$work/f" 2> "$work/fc"
python3 crosscheck.py --counts "$work/rc" "$work/fc" --forward "$work/f"
python3 certify.py "$DRAT_TRIM" --matches "$work/r" --audit "$work/f"
python3 transfer.py
~~~

The runs above used GCC with -march=native on the local CPU. The order-26 prefix also passed an undefined-behaviour sanitizer build. To replay the archived rows alone, omit the two options on certify.py. Its optional --generate writes the new archive using PySAT Glucose4 and retains the old sample archive. The optional --queue on crosscheck.py accepts a local copy of the matching solver queue with its additional inputs. A NetworkX graph-hash warning can be ignored since exact permutations are checked.

The first two C++ arguments bound $N$ inclusively. Two more restrict $n$, and a further pair restricts $t$. Use the default full runs for the table. Compiling with -DOLD_PREFIX substitutes the earlier ordered generator. For example, use arguments 27 27 to repeat the order-27 comparison. The text archive with LF endings has SHA-256 `a86cb010680b0af63a0fdd952be6804886f87496d6e0e9f271225694b706c0de`. The new compressed proof archive has SHA-256 `48cfd81af0f6002e82839aeb3d560f5fec1c29252dc886affd23d171938d0880`.
