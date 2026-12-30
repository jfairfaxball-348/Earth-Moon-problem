# Pure structural dense-core exclusion in a minimum counterexample

30 Dec 2026, 14:28 UTC. Strengthens DENSE_CORE_RHO22_EXTENSION by removing its color-compatibility condition when used against a vertex-minimal counterexample. Entire original graph and core order arbitrary.

Suppose G is a vertex-minimal biplanar graph not 11-colorable, so every proper induced subgraph is 11-colorable and d_G>=11. Put rho(Y)=6|Y|-e(G[Y]); for |Y|>=3, biplanar Euler gives rho(Y)>=12.

## Theorem

There is no proper induced P with all three conditions:

1. rho(P)<=22;
2. every outside vertex has at least two neighbors in P;
3. at least three vertices lie outside P.

Thus minimal bad G has no arbitrary-size dense twice-dominating core except possibly one- or two-vertex complements. No palette constraint on P, no choice of its proper coloring required.

### Proof

Let X=V(G) minus P, n=|X|>=3, r=e(P,X). Minimum degree gives r+2e(X)>=11n. Hence

    rho(P)-rho(G)=r+e(X)-6n >= 5n-e(X) >= 5n-binomial(n,2).

Since rho(G)>=12, rho(P)<=22 implies the left side<=10. For n=3,...,8, the right side is respectively12,14,15,15,14,12, so these complement orders are impossible. In particular n>=9.

As long as some exterior v has at least ten neighbors in P, add it to P. This preserves twice-domination of the remaining complement and decreases rho(P) by at least four, since rho(P+v)=rho(P)+6-d_P(v). The complement cannot first reach order8: at such a step the same inequality contradicts rho(P)<=22 (and the global minimum-degree property does not change). Thus P remains proper throughout. More directly at most two such additions are possible, because once there is a ten-contact vertex, P has at least ten vertices and its Euler deficit thereafter cannot go below12. Stop when no vertex has ten or more contacts.

Now P' is proper and 11-colorable by minimality, rho(P')<=22, all remaining vertices have 2..9 neighbors in P'. Any proper 11-coloring of P' therefore has at most nine distinct colors seen by each outside vertex. Apply DENSE_CORE_RHO22_EXTENSION to extend it, a contradiction. No assumption that the original coloring of P could be maintained during absorption. The imported local-list theorem is only used on its rigorous hypotheses.

## Further universal consequences

For every proper P with rho(P)<=22 and complement at least3 in a minimum counterexample:

- The complement is at least9, regardless of domination.
- If any subset growth using vertices with at least6 contacts is performed, rho does not increase. Such growth cannot reach complement order8 (as above). Continue until no more such vertices. The resulting P' remains proper and has some outside vertex with at most one contact (by theorem), and *every* outside vertex has at most five contacts.
- For any original P with rho(P)<=22 and n outside vertices, r=e(P,X)<=n+20. Indeed from r+2e(X)>=11n, rho(P)-rho(G)=r+e(X)-6n >=(r-n)/2. In particular the number of outside vertices with at most one P neighbor is at least (n-20)/2 if positive, because all others contribute at least two to r. This is genuine arbitrary-order separation pressure: large complements of low-deficit cores cannot be mostly twice-covered.

These structural implications do not prove such a core is unavoidable. They sharpen the global target from a compatible precolored core to a pure graph-theoretic dense twice-dominating subset.

## Small edge-cut palette gluing (separate sufficient condition)

Suppose G partitioned into nonempty proper parts P,X, each 11-colored. Form 11x11 forbidden-pair matrix F of color labels, with (a,b) forbidden when at least one cut edge joins an a-colored P vertex to b-colored X vertex. A permutation of X's colors eliminating every cut conflict is a perfect matching in the complementary allowed matrix. Hall obstruction is an all-forbidden rectangle of r rows and 12-r columns, some 1<=r<=11 (take the rows witnessing Hall and choose that many columns outside their neighbor set). Thus <=10 cut edges always glue (also direct union bound). At most19 cut edges can fail gluing ONLY if all eleven entries of a row or column occur, because r(12-r)>=20 for 2<=r<=10. Consequently if both sides have at most ten distinct color labels on their respective boundary vertices, any cut of at most19 edges is gluable. In particular if each side has at most ten boundary vertices, this is automatic for every coloring and such a bipartition cannot occur in minimal G.

For cut exactly11, a nonextendible coloring pair forces every cut edge to be represented by a distinct pair, all edges on one side monochromatic, and all eleven on the other side distinct. For 12..19 the full row/column remains necessary but extra entries may occur. This is a pure exact two-part gluing theorem for arbitrarily large parts, not a claim that every dense-core cut has <=19 edges or small boundary. Potential use with sparse terminal quotient reductions.

Universal bound still12.
