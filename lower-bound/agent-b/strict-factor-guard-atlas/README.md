# Guarding the eight triple classes of a 24-site body

Construction principle with a complete scoped exclusion for one architecture. This is not a ten-colour biplanar witness.

Use p universal and q adjacent to p and exactly the eight old guard sites A. The other sixteen old sites are B. If the 24 old sites have independence number at most three, any nine-colouring of the full graph must partition them into eight independent triples: p reserves its own hue. If A hits every triple usable in a full factor, q has no available hue. Hitting *all* independent triples is unnecessary and would actually give an independence-three graph with a universal vertex and order 26, ruled out by [Paper 135, Theorem 1](https://rstation.ai/problems/earth_moon/papers/135).

The strict guard mechanism makes every old independent triple use at most one A site. Then exactly one guard belongs to each of the eight classes. Here A is specifically K8 with two disjoint edges absent. The endpoints of each missing pair must collectively see every B site. Each individual A site must hit every independent triple of B, to prevent an independent four. We require alpha(B) at most three. Independent triples entirely in B may exist; they cannot occur in a full factor. The exclusion does not cover different missing graphs on A or rules allowing unused double-guard triples.

## Why only 35 outside shapes need checking

Let t be the minimum size of a set meeting every independent triple of B, and m its edge count. The guard contributes 26 edges and p and q another 33. The two missing guard pairs require at least 32 cross contacts and the other four guards at least 4t. Euler on 26 sites gives m+4t ≤ 53. Also omega(B) ≤ 7 because p is universal.

Choose such a minimum transversal T, so B−T has independence at most two. If a pair in T is nonadjacent, it must collectively see at least |B−T|−7 sites of B−T. Otherwise at least eight unseen sites remain, and two of them are nonadjacent because omega(B) ≤ 7, making an independent four.

* t=0 requires m≥56 by Mantel applied to the complement. t=1 requires at least 49 edges on the fifteen sites of B−T. Equality is the only case in budget, and the Mantel equality gives a K8 in B−T, forbidden.
* t=2 leaves m≤45 and e(B−T)≥42. A nonadjacent pair in T would need seven neighbours outside T, but at most three extra edges exist. Thus T is a clique. The complement of B−T has at least 47 edges, more than the nonbipartite triangle-free bound 43 below. Thus B is two cliques of size 7 and one of size 2, with up to two extra edges.
* t=3 leaves m≤41 and e(B−T)≥36. A nonedge in T would need six neighbours; at most five extra edges exist. Thus T is a clique. The complement of B−T has at least 40 edges, above the bound 37. The two cliques there have sizes 7 and 6. This gives (7,6,3) with up to two extra edges.
* t=4 leaves m≤37 and e(B−T)≥30. If T had at most two edges, it would contain two disjoint nonedges, each needing five incidences to B−T, but only seven extra edges exist. Thus T has at least three edges; then at most four contacts remain and any nonedge is impossible. T is K4. The complement of B−T has at least 35 edges, more than 31. This gives (6,6,4) with up to one extra edge or (7,5,4) with none.
* t≥5 is ruled out by m≥35 (Turan on the K4-free complement).

In a nonbipartite triangle-free graph, choose the shortest odd cycle, of length l≥5. It is induced. Any outside vertex has at most two neighbours on it: three would give an odd gap of length at most l−4, and therefore a shorter odd cycle using the outside vertex. Mantel on the other vertices gives at most l+2(n−l)+floor((n−l)^2/4) edges; for n=12,13,14 the bound is maximized at l=5, yielding 31,37,43.

Every extra edge goes between blocks. With at most two extras, the touched vertices in each block can be moved onto its first two labels. Exact isomorphism pruning leaves 12, 19, 3, and 1 shapes in the four respective families.

## Evidence and construction consequence

The replay generates all contact clauses from these templates, with only necessary Euler inequalities and forbidden literal cliques. It checks each UNSAT proof using DRAT. It does not assume guessed old owners, a fixed embedding, or a placement timeout. A viable alternative can use genuine overlap among the missing guard pairs or allow double-guard triples that provably do not occur in any factor. Another exact certificate is a weighted tightness rule on the old independent sets: the total vertex weight is eight times the maximum independent-set weight, and every class avoiding q's neighbours is strictly lighter. This permits different actual shapes while still preventing an ordinary nine-colouring.

Run python replay.py --help. Proof generation uses Python's NetworkX and python-sat with Glucose4, and replay uses a separately built drat-trim.
