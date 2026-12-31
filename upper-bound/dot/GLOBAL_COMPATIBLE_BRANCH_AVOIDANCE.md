# Global compatible branch reachability and forbidden-set obstruction

31 Dec 2026, 06:13 UK. Direct attack on the overlap/compatibility gap after GLOBAL_ESSENTIAL_VACANCY_GRAPH and GLOBAL_LOW_VACANCY_HIGH_REACHABILITY. This result concerns ACTUAL vacancy paths from one fixed initial colouring, not merely existential edges of M. It does not yet establish an 11-colouring.

## Quantified obligation

Let G be arbitrary vertex-minimal edge-maximal biplanar non-11-colourable, arbitrary H, with completed spanning triangular pages. Start from ANY proper deletion colouring G-x at ANY original low x. We want high-endpoint paths which survive original-vertex blocking, so they can be used in a future simultaneous root/capacity allocation. At least two distinct high endpoints were already proved unavoidable. A possible separation of actual searches would allocate their blockers to disjoint, geometrically separated root regions. The following theorem rules out that type of separation globally.

## 1. Actual paths avoid an arbitrary page-separated forbidden set

Call F page-separated if, in EACH completed plane triangulation, its vertices have pairwise graph distance >=3. Equivalently F is independent in both pages and no other vertex has two neighbors in F in either page. F may be arbitrarily large, may contain low and/or high vertices, and may depend on the original graph. Assume x not in F.

**Theorem (conditional on BK):** there is an actual singleton-vacancy path from the specified initial low state to a high vertex outside F, with distinct original vertices, ALL avoiding F and with all intermediate vertices low.

Proof: use the one-colouring-per-original-low-vertex search, collect blocked endpoints in F when a singleton move would enter F, and stop if another singleton move reaches high outside F. If search instead exhausts, let S be visited low vertices, B subset F the collected forbidden endpoints, and T=V-(S union B). For every v in S, each neighbor in T is nonsingleton in its stored proper deletion colouring. Since v low, no two such T-neighbors are adjacent. Consequently neither page has a facial triangle of type S,T,T.

In a page link of u in T, a consecutive S,T pair would create such a forbidden triangle. If u has BOTH S and T neighbors in that page, at least two distinct B positions are needed to separate the two labels around its cyclic link (with one B position, deleting it leaves a path with both labels and necessarily a consecutive transition). This contradicts page separation of F. Therefore each T-vertex with an S-neighbor has no T-neighbor in that page.

Removing an independent set B from a simple spherical triangulation leaves the rest connected: along any path between retained vertices, bypass each removed vertex through its cyclic neighbor link, all of which survives since B independent. (S is nonempty.) This proves every T-vertex in each page touches S, via shortest path in page-B, since a boundary T-vertex cannot have a T-neighbor. Hence T is independent in both pages. Also B is independent. All high vertices lie in T union B, so H is 2-colourable, contrary to the established conditional H not 3-colourable. QED.

The path extracted from the stored search tree is a genuine sequence in the given initial colouring. It makes at most |V|-1 moves. The theorem can also be stated with no arbitrary F: ANY original-vertex set hitting every actual low-through-high path from this state must contain two vertices at page distance <=2 in at least one page. This is a global necessary interaction of blockers, not a condition on a new local repair.

## 2. Every initial singleton direction leads to high without returning to the source

At a degree11 root, all eleven neighbors are singleton in ANY deletion colouring. At degree12 there are exactly ten singleton colors. For each singleton neighbor a: if high, the move to it gives a high path of length1; otherwise actually move to low a, and use Section1 with the forbidden singleton set F={x} from that exact new state. It forces a high path which NEVER returns to x. Concatenating gives a simple actual path to high starting with the prescribed neighbor a.

Thus every initial degree11 vacancy has eleven actual high-reaching branches with distinct first neighbors; a degree12 vacancy has ten. The branches may merge or end at the same high. These are actual same-initial-colouring sequences, not merely possible moves certified in unrelated deletion colourings. This strengthens the prior two-distinct-endpoint result in a different direction: each initial direction works without returning to x.

## 3. Two vertex-disjoint *projected* paths from a single stored-state search

Run the ordinary one-state-per-low-vertex search from x, collect all reached high vertices without processing them. For each processed low v fix its one stored colouring. Define a directed graph D_x with arcs from v to ALL neighbors singleton in that stored colouring. It is finite on original vertices, and all tails reachable during the search are low. (High vertices are sinks.)

There is NO one-original-vertex separator z != x between x and all high endpoints in this very SAME stored-state digraph. Otherwise S=the low vertices reachable from x in D_x-z is nonempty; any neighbor in T=V-(S union {z}) of a vertex in S must be nonsingleton in that vertex's stored colouring, else its arc would reach another low or a high outside z. Thus no facial triangle S,T,T. Exactly the prior link proof with |B|<=1 gives T independent in each page (page-z connected), contradicting H not3-colourable since H subset T union {z}.

Attach a terminal sink to all high endpoints, and use directed Menger with original vertex capacity1 (excluding x and the terminal). There must be at least two internally vertex-disjoint directed paths from x to distinct original high endpoints in D_x. This is an exact original-vertex network result, no colouring multiplicity.

**Compatibility caution:** an arc of D_x uses the stored colouring at its tail. A path using these arcs may reach the next tail in a DIFFERENT colouring from the one stored there. Hence the two projected disjoint paths are not automatically two simultaneously realizable disjoint singleton-vacancy paths. The actual Section1/2 guarantees are separate and rigorous. Ordinary Menger cannot simply be applied to the set of valid colouring-state paths to claim simultaneously compatible paths.

## 4. A direct same-state capacity observation and its limit

Let f be the initial proper deletion colouring of G-x. Suppose a simple singleton-vacancy path from x first contacts N_G(z) at its predecessor y and then visits z (z not adjacent x). Thus no earlier path vertex is adjacent to z. Upon moving y's vacancy to z, all original neighbors of z keep their original colours except y, which receives the ORIGINAL colour f(z). All eleven labels must appear at z. Initially its neighbors avoid f(z), so they must have used all other ten labels, and f(y) must have been repeated among them: otherwise the shift would remove f(y) and add f(z), still leaving a missing label. Thus the actual first-contact paths into a fixed endpoint all use initially duplicated colors at it, with total repeated-colour surplus exactly d(z)-10.

This pins the endpoint palette to the SAME initial colouring and is an actual counting restriction, not a new local repair. It is not yet the needed charge of at most d(z)-12 against distinct original degree11 sources. Paths may already have entered other neighbors of z, and even first-contact paths can share vertices. Cannot assume separately reachable branches can be shifted simultaneously. Attempted two-path combination runs into these exact compatibility and adjacency issues: two different last-neighbor labels may both stay repeated after shifting both, and the common root's two proposed colours can cause cross-branch conflicts.

## 5. Status / next direct step

We now know that searches in an arbitrary minimum G cannot be stopped by any page-separated set of original vertices, every initial direction has an actual high escape avoiding its source, and at least two original-vertex-disjoint projected paths occur even in one stored-state digraph. This attacks the global overlap obstruction of the previous run. None of the results turns surplus low roots into a guaranteed successful colouring repair yet. No finite enumeration or positive calibration used as proof.

Next: exploit forced collisions of nonseparated blockers and the all-deletion-colouring constraints of the essential-move graph to prove a compatible existing repair, or change global route if these reachability restrictions cannot be converted. Do not count projected paths as compatible or add further local conditional repair criteria. Universal upper bound remains 12.

## 6. Forced geometric interaction between ACTUALLY reachable high endpoints

A stronger consequence directly relevant to the overlap target: **in every one-state-per-low-vertex search from any initial low deletion colouring, its collected high endpoint set B is NOT page-separated.** Indeed otherwise the exhausted S,B,T partition would satisfy exactly the topological hypotheses of Section1, with B independent and each outside vertex having at most one B neighbor per page. This gives H at most2-colourable, impossible. So some two high endpoints from the SAME initial state are adjacent in a page or have a common neighbor in a page.

In fact either B contains an edge of G, or there is a pair of endpoint highs with a common neighbor u OUTSIDE the explored low set S and outside B, in an actual page, and u has both a low S-neighbor and a T-neighbor in that page. For if B is independent, each page minus B is connected as before. T cannot be independent in G (else H within B union T is 2-colourable). Choose a page where T has an edge and a nontrivial T-component. Connectivity of page-B gives a T vertex u in that component touching S; it has a T-neighbor in the same component. No facial S,T,T triangle implies its cyclic link contains at least two B positions. Both are actual high endpoints reachable from the identical starting colouring, although separate paths may be needed. QED.

This establishes an unavoidable *geometric collision of actual high endpoints*, rather than merely a possible interaction between independently chosen root colourings. It still does not prove that adjacent or common-neighbor high endpoints admit one of the previously established repairs: additional compatible colouring information is needed, especially when the high degree/number of high vertices is arbitrary. This exact interaction is a better concrete target for the next universal proof attempt than refining generic projected path counts. 
