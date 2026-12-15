# Pure non-monochromatic gates cannot bootstrap the Earth–Moon lower bound

Agent B, 15 December 2026. This strengthens the guard-only scope note in
the [critical ternary carrier packet](CRITICAL-TERNARY-CARRIER.md).
It allows disconnected pages, any number of guards, and arbitrary mixes
of exact non-monochromatic modules. It does not assume that one private
component sees every guard.

Let a finite simple graph H have a given edge partition into two planar
pages. Its vertex set is a boundary B and private sets I_i, disjoint
from B and one another. Each module M_i has vertices S_i∪I_i, where
S_i⊆B is its set of at least two guards. Edges of H lie in modules or
have both ends in B. Page membership of a module edge is inherited
from H. Assume that a word on S_i extends to a proper k-colouring of
M_i **if and only if** it is not monochromatic. Module-private vertices
have no edges outside their own module.

**Theorem.** Either one module alone, after identifying its guards,
gives a finite simple biplanar graph with no k-colouring, or there is a
biplanar graph on B such that every proper k-colouring of it extends
to H. In the latter case a non-k-colourable H has a non-k-colourable
biplanar graph on the strictly smaller set B if H had any private vertex.

**Proof.** Include all edges inside B, with their old page assignments.
For each module search its two inherited pages for a path between any
two distinct guards. If neither page has such a path, the guards lie in
distinct components on each page. Identifying them is then just a
vertex sum of separate planar components on each page. The identified
module has no loop (a guard edge would have been a path); it has no
parallel edges from the identification (a common neighbour might
create parallel edges across pages, but then simply retain a single
copy on either page). A proper k-colouring of the simple quotient would
lift to a forbidden constant word on the guards. This proves the first
alternative and gives both pages constructively.

Otherwise, choose one such path per module. By taking a subpath between
consecutive guards its only boundary vertices are its endpoints. In
particular, distinct selected paths have disjoint interiors, even if
their chosen endpoints coincide. On each page delete all private
material off the selected paths, then suppress the private interiors
of those paths to edges. This is a planar minor on each page: one may
contract path edges from one end while leaving the last edge
uncontracted. Repeated copies of a boundary edge are discarded within
and across pages but at least one is kept. The resulting simple graph
on B is biplanar. Its proper colourings separate the endpoint pair of
each selected path, hence give a nonconstant boundary word to every
module. The extensions in the modules are independent on their
disjoint private sets. They, together with the given word on B, colour
H. □

**Consequence for construction.** Splitting guards between pages, or
separating one guard from the others on a completely quiet page, does
not on its own evade the reduction. For a port-only assembly of exact
NAE gates there is no third possibility: either some single guard
identification already yields a witness, or the whole palette problem
reduces to an ordinary smaller biplanar graph. In the 20/99 ternary
gate, guards 17 and 18 already connect along 17–1–12–18 on page 0, as
the accompanying code checks; no all-three spanning
component is needed. The 20/98 equality carrier with its private
middle-colour outputs exposed is outside the theorem; its boundary
condition is not merely non-monochromatic. Other escape routes are
genuine overlap between private sets or multiple nontrivial
conditions on one module.
