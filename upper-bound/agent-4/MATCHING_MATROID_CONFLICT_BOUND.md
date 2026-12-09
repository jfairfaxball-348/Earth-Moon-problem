# Matching matroids and the K4,4 conflict exclusion

9 December 2026 — Agent 4. Continuation of RESIDUAL_K7_FOREST.md,
RESIDUAL_PALETTE_ANCHORS_AND_ALTERNATING_POOLS.md and the earlier K5,5
checker. **Proved:** the selector conflict graph below contains no K4,4.
The matching obstruction is exactly a rank deficit of a matroid, so a
topological matroid transversal theorem applies without treating separately
exposable clique nodes as simultaneously exposable. In particular, arbitrary
matching deficiency is eliminated when the selector conflict degree is at
most four. With degree five allowed, every pure nontrivial pair-forest
obstruction has rank deficit at least six and requires many vertices whose
five exterior neighbours are all inside the obstruction pool. The argument
also includes singleton K7s and isolated six-overlap pairs. Triangle-overlap
components are not included in this selector theorem.

## 1. Candidate groups and the exact matching matroid

Let H be the hypothetical 11-vertex-critical graph with Delta(H)<=11 and
omega(H)<=7 from RESIDUAL_K7_FOREST.md. Every proper induced subgraph has a
ten-colouring. Consequently H has no nonempty induced d1-choosable graph R:
its available lists after colouring H-R have size at least d_R(v)-1.
This uses ordinary vertex criticality only.

Suppose its actual K7 intersection forest consists of nontrivial trees
with only size-two overlaps, singleton K7s, and isolated size-six pairs.
All overlap pairs in the nontrivial trees are disjoint and saturated:
their vertices have their full eleven neighbours in the union of the
two endpoint cliques. No assumption is made about extra edges between
private groups. Let T be the union of the nontrivial pure-pair trees
and write delta=|V(T)|-2*nu(T), where nu denotes maximum matching size.

Use the Gallai-Edmonds decomposition of T:
D consists of vertices exposable by a maximum matching, A=N_T(D), and
C=V(T)-(D union A). Since T is bipartite, D is independent (each factor-
critical D-component is a singleton); C has a perfect matching; each
maximum matching saturates A into D and perfectly matches C. Conversely
any matching saturating A into D, together with a perfect matching of C,
is maximum. In particular delta=|D|-|A|.

Let N be the transversal matroid on D whose independent sets can be
matched injectively into A in the bipartite D-A graph. Its rank is |A|.
The bases of N^*, its dual, are exactly the exposed-node sets of maximum
matchings of T. For every d in D let P_d be the actual private vertices
of its K7 (those belonging to that K7 alone). Then

    |P_d| = 7 - 2 deg_T(d) >= 1.

Replace each d in N^* by the parallel class P_d. This defines a matroid
M_T on the private representatives, of rank delta. It is loopless
because each d in D is exposable. Its bases choose one representative
per exposed clique for an actual compatible maximum matching, not for
a collection of individually possible matching choices.

Also add the uniform rank-one matroid on the seven vertices of every
singleton K7, and on the six common vertices of every isolated
six-overlap pair (one common representative hits both). Take their
direct sum with M_T, called M, on ground set E. Perfectly matched
components of T require no private candidate group. Each group is
a clique of H, and its underlying K7 is disjoint from the underlying
K7 of any other group: D is independent in the full pure-pair
intersection forest, and isolated components do not intersect anything.
For a six-core group either of its K7s can be its underlying K7.

Let F be the graph on E of actual H edges between distinct groups,
deleting within-group edges. Each ordinary private or singleton
candidate has six neighbours in its K7 and hence degree <=5 in F;
each six-core candidate has seven neighbours in its pair union and
hence degree <=4 in F. Every M-base independent in F is independent in
H (it uses at most one vertex of each group). Choose its corresponding
maximum matching of T and one arbitrary saturated vertex of each
matched overlap pair. Saturation proves that these added vertices
conflict neither with one another nor with the base. This gives a
global independent set hitting every K7, including across components.

## 2. New finite-to-global exclusion: F contains no K4,4

Assume a K4,4 subgraph of F, with shores of four vertices each. The
clique groups of these eight vertices cannot straddle the shores,
as every cross edge is in F and F omits all within-group edges.

Inside a shore the induced H graph consists of the disjoint cliques
of the candidate groups, plus a matching between distinct groups:
every vertex already has four exterior neighbours in the opposite
shore, and can have at most one additional exterior neighbour.
These assertions include six-core candidates, whose exterior budget
is only four.

There are nine isomorphism types of possible four-vertex shore
graphs. For lexicographic edge order
(01,02,03,12,13,23), their canonical bitmasks are

    0, 1, 3, 11, 12, 13, 15, 30, 63.

The checker enumerates all labelled group assignments and all 64
edge sets, checks the clique-plus-matching condition, and canonicalizes
under all 24 permutations. It does not rely on a guessed list of
shore types.

The induced H graph on the two shores is the complete join of the
two shore graphs. Its clique number is the sum of theirs. This sum
is <=6, not merely <=7: a K7 of the join would use multiple candidate
groups (each shore has size four), hence would be an actual additional
K7 through a candidate that, by definition, belongs only to its own
K7 or its own isolated six-overlap pair. All K7s are included in the
intersection graph, so this is impossible.

Exactly 42 unordered pairs of shore masks have clique-number sum <=6.
For 41 of them, check_conflict_k44.py gives an exact nonzero signed
graph-polynomial coefficient with each exponent <=d_R(v)-2. By the
Alon-Tarsi/Combinatorial Nullstellensatz list-colouring criterion these
induced graphs are d1-choosable, contradicting criticality.

The only remaining pair is (11,11), the join of two copies of K3+K1.
The three vertices of either triangle belong to a single candidate
group: a triangle spanning groups would require two intergroup
edges at some vertex within the shore, contrary to the matching
condition. Let C0 be the underlying K7 of the first triangle group.
The other five vertices of the eight-vertex join lie outside C0.
Their underlying clique(s) are disjoint from C0. Each has four
exterior neighbours already in the eight-vertex join, so all five
together have at most five further edges into the four vertices of
C0 outside the chosen triangle. Hence at least one of these four
vertices, say x, has at most one edge to those five vertices.

Add x to the induced graph. It is complete to the first triangle
and has either zero or one extra edge to the five other sites.
There are just three orbits for that possible extra edge: the first
shore's isolated vertex, the second shore's triangle, and the
second shore's isolated vertex. All four nine-vertex graphs have
exact nonzero coefficients (2,2,-2,2 respectively) within the d-2
caps. Thus they too are d1-choosable, a contradiction.

This exhausts the K4,4 possibilities without requiring an induced
K4,4 in F, an unproved monotonicity of list certificates under
edge addition, or any planar contraction. The previous K5,5
exclusion is strictly subsumed.

The new checker was independently replayed by exact integer
coefficient extraction in Python and independently generated by a
memoized JavaScript coefficient search: 41 signed eight-vertex
coefficients and four nine-vertex coefficients. The Python replay
also verified complete mask coverage. No hosted computation.

## 3. Rank loss is a Hall deficiency with an exact capacity identity

Write r for the rank of M. In the matroid-complex transversal theorem
of Aharoni and Berger (The intersection of a matroid and a simplicial
complex, Trans. AMS 358 (2006), 4895-4917, Theorem 4.5,
https://doi.org/10.1090/S0002-9947-06-03833-5), a sufficient condition
for an M-base in the independence complex of F is

    eta(Ind(F[W])) >= r-r_M(E-W)      for every W complement of a flat.

Here eta is homotopical connectivity plus two, with the usual
infinite value for contractible complexes. A flat contains all or
none of every nonloop parallel class. All our groups are nonloop
parallel classes (possibly singleton classes); hence W is a union
of complete candidate groups. Write U subset D for its nontrivial
tree groups, x for its singleton K7 groups, and y for its six-core
groups. Define k=r-r_M(E-W), its rank loss.

The dual-matroid rank formula and Hall's deficiency formula give

    k_T = delta-r_{N^*}(D-U)
        = |U|-r_N(U)
        = max_{S subset U} (|S|-|N_T(S)|),
    k = k_T+x+y.

Select any maximizing S (take S empty if k_T=0), and write s=|S|,
a=|N_T(S)|, c=number of connected components of the bipartite graph
between S and N_T(S), containing every edge of T incident to S.
When S is empty take s=a=c=0. This graph is a forest and has
s+a-c edges. It need not include edges of T between two A vertices.
Every nonempty component contains an A vertex because T has no
singleton components. As T is subcubic,

    a >= c,         a >= k_T-c.

The first inequality follows from one A per component; the second
from s+a-c <= 3a and s-a=k_T. The exact private capacity is

    p_S = sum_{d in S}(7-2 deg_T(d))
        = 7s - 2(s+a-c)
        = 5k_T + 3a + 2c.

In particular 3a+2c >= (5/2)k_T: for c<=k_T/2 use
a>=k_T-c; for c>=k_T/2 use a>=c. Therefore, writing p=|W|,

    p >= p_S+7x+6y
      >= (15/2)k_T+7x+6y.                         (1)

The coefficient 15/2 is attained abstractly by a disjoint union
of K1,3 clique trees: D consists of three leaves per star, with
deficiency two and fifteen private candidates. This is a capacity
sharpness example, not an actual critical H or a failed selector.

If a_j is the number of A-side vertices of degree j in the
bipartite Hall forest, then

    a_3-a_1 = k_T-c.

Thus the deficiency is exactly a surplus of degree-three
neighbours over degree-one neighbours, plus the component count.
We never replace F[W] by F[P(S)] in a connectivity statement:
connectivity is not monotone on induced subgraphs. S is used for
a cardinality lower bound on W only.

## 4. Connectivity with no dense conflict bicliques

Use the edge-explosion game: an offered edge can be deleted, or
exploded by deleting its endpoints and all their neighbours. The
payoff is the number of explosions, infinite if an isolated
vertex occurs. Denote the optimal guaranteed payoff by Psi_e.
Adamaszek and Barmak, On a lower bound for the connectivity of the
independence complex of a graph, Discrete Math. 311 (2011),
2566-2569, Theorem 1,
https://doi.org/10.1016/j.disc.2011.06.010,
prove eta(Ind(F)) >= Psi_e(F) for homotopical eta. The preprint
statement is also available at
https://mate.dm.uba.ar/~jbarmak/indep-revised2.pdf .

Aharoni, Holzman, Howard and Sprussel, Cooperative colorings and
independent systems of representatives, EJC 22(2) (2015) P2.27,
Theorem 4.3, https://doi.org/10.37236/2488, prove the *game bound*
Psi_e(B) >= |V(B)|/(2d-1) if Delta(B)<=d, d>2 and B has no
K_{d,d} as a subgraph. We use the game bound, together with
Adamaszek-Barmak, not an unproved identification of homological
and homotopical connectivity. The hypotheses and theorem texts
were inspected; the PDF screenshot endpoint failed for the EJC
paper. These are imported theorems, not independently reproved.

The K4,4 exclusion implies K5,5 exclusion. Thus for every W,

    eta(Ind(F[W])) >= p/9.                         (2)

There is a second bound involving q, the number of degree-five
vertices in F[W]. This is a new elementary game argument:

    eta(Ind(F[W])) >= (p-2q)/7.                     (3)

Proof: while the current graph has a degree-five vertex, offer an
edge incident to one. Edge deletions do not add vertices or
increase degrees. In each explosion let h be the number of
degree-five endpoints, either one or two. At most 8+h vertices
are removed, which is at most 7+2h. Every such endpoint was
degree five in the original F[W] and is removed permanently,
so the sum of h over all these explosions is <=q. If b explosions
occur in this phase, at most 7b+2q vertices have been removed.
At the end of the phase the remaining graph has maximum degree
at most four and still has no K4,4 (the forbidden subgraph
condition survives edge and vertex deletion). The d=4 game
bound guarantees at least its remaining vertex count divided
by seven further explosions. Hence total payoff is >=
b+(p-7b-2q)/7=(p-2q)/7. An isolated vertex at any stage gives
infinite payoff and only helps. This proves (3) for all p and q,
including q=0, with no connectivity monotonicity claim.

## 5. All-order exclusion and necessary obstruction inequalities

If there is no independent K7-hitter, in particular M has no
independent base in F. The contrapositive of the matroid-complex
transversal theorem supplies a W with k>=1 and integer
eta(Ind(F[W])) <= k-1. Equations (1)-(3) imply simultaneously

    (15/2)k_T+7x+6y <= p <= 9(k-1),
    p-2q <= 7(k-1),      k=k_T+x+y,                 (4)
    5k_T+3a+2c+7x+6y <= p.

Consequences, valid at arbitrary order:

* Pure nontrivial pair forests: k=k_T and p>=15k/2. The first
  inequality implies k>=6, hence total matching deficiency
  delta>=6. This supplies the full proof of the earlier session's
  total-deficiency-five exclusion, including arbitrary exterior
  conflicts. Also 3a+2c<=4k-9.
* Pure nontrivial pair forests with conflict maximum degree <=4
  have a global hitter for EVERY deficiency. Indeed q=0 would
  force p<=7(k-1), contradicting p>=15k/2.
* More generally, mixtures of pure pair trees, any number of
  singleton K7s, and at most six isolated six-overlap pairs
  have a hitter whenever Delta(F)<=4. Then p>=7k+k_T/2-y
  >=7k-6>7(k-1). This includes arbitrary singleton populations,
  not just forests of nontrivial components.
* All singleton K7s, no other components: failure requires
  k>=5 distinct groups in W, and q>=4.
* All six-overlap pairs, no other components: F already has
  maximum degree <=4. Failure requires k>=7 pairs in W.
* In every pure nontrivial pair-forest obstruction, the second
  inequality requires
      q >= ceil((k/2+7)/2) = ceil(k/4+7/2).
  Each such candidate is degree eleven in H and all five of its
  exterior neighbours are in W, outside its own K7. This follows
  because the candidate already has six neighbours in its own
  K7 and the five conflict neighbours are all additional.
  In the original Delta(G)<=12 reduction it therefore has
  exactly one parent in the first independent set I and no
  neighbours in (G-I)-H. The obstruction pool now has a
  quantitatively forced collection of completely closed
  exterior neighbourhoods, not just a large abstract matching
  deficiency. More generally (4) gives
      2q >= 7+k_T/2-y.
  The q vertices belong to W; we do not claim they must lie in
  the potentially smaller maximizing Hall witness S.

The implication from a K7-hitter to a contradiction in H is as
in RESIDUAL_K7_FOREST.md: extend it to a maximal independent set
J. H-J has Delta<=10, omega<=6, but chi>=10. Brooks and the
Cranston-Rabern clique bound at Delta=10 contradict this.
Thus the above positive selector cases cannot occur in the
critical residual.

## 6. Scope and next mathematical target

The new theorem controls arbitrarily large deficiency under a
conflict-degree or Hall-pool condition. It is not a proof for
all forests. Large populations of fully closed degree-five
private candidates can evade (4), and the six-core group capacity
six is below the degree-four topological denominator seven.
Triangle-overlap components require handling the nonsaturated
triple representative simultaneously with matching choices;
they are not covered here.

The most useful next problem is to exploit the forced q closed
neighbourhoods: each contains five private candidates outside its own
underlying K7 group (not necessarily in five different groups) and has a unique I-parent in G. Use the
maximum-cardinality K8-hitter exchange, exterior palette rigidity,
and actual 12-criticality to rule out sufficiently many such
closed high sites, or prove a stronger degree-weighted explosion
bound using additional algebraic exclusions. No assumption that
the original I exists independently of the external reported
first-stage theorem is made. No improvement to the unrestricted
Earth-Moon interval 9 <= chi_2 <= 12 is claimed.

## 7. Checkpoint audit and base-packing corollary

The capacity identity in section 3 also records the earlier base-packing
observation: in a nontrivial pure-pair forest, M_T has seven pairwise
disjoint bases. By Edmonds' matroid union/base-packing criterion, t
disjoint bases exist iff |E-X| >= t(r-r_M(X)) for every X subset E.
It suffices to check flats X (replace X by its closure without changing
rank and only shrinking E-X). Equation (1) gives this with t=7.
A disjoint union of stars K1,3 is an abstract sharpness control for
the integer guarantee: each star has rank two and fifteen candidates,
so eight disjoint bases are impossible. Packing bases alone does not
guarantee an independent base, which is why section 4 uses the
independence complex.

Repository checkpoint (9 December): all 68 nonzero conflict
coefficients in the two committed checker tables were independently
recomputed from the exact files on main by memoized signed coefficient
extraction: 23 K5,5, 41 K4,4 joins and four ear patches. All target
degree and exponent caps passed. This is an exact replay of the
committed data, not a claim to have executed a hosted workflow.
The first-stage external theorem remains a dependency rather than
an internal theorem. The published Aharoni-Berger Theorem 4.5 and
Aharoni-Holzman-Howard-Spruessel Theorem 4.3 statements were checked
again against the article text. The latter PDF screenshot endpoint
failed; the theorem statement and proof text were accessible.

For completeness, the earlier audit of the first-stage algebraic
patterns checked the following two signed coefficients, using the
orientation (x_u-x_v) for u<v, consecutive blocks numbered in order:
* A path of five K3 blocks with complete joins between consecutive
  blocks: target (0,2,3,3,5,6,4,5,6,3,4,5,0,2,3), coefficient -1.
* A ring of five K3 blocks with complete joins between consecutive
  blocks, plus vertex 15 complete to blocks 0 and 4:
  target (3,6,7,1,5,6,2,4,6,2,5,6,0,5,6,2), coefficient -1.
These are the two individual algebraic patterns audited in the
external first-stage investigation; they do not verify all
configuration coverage or the entire external K8-hitter argument.
