# Agent B: small certificates from the lattice of independent triples

**Native calibration.** In the attached 24/111 biplanar graph, derived from
the rStation G25k calibration by deleting site 5 then using consecutive
labels, all 328 independent triples contain exactly two of the 17 marked
sites. The independence number is three. Thus eight colours cannot
partition the 24 vertices: every class would be a triple, but summing
their marks would give an even number. Two actual rotations and an ordinary
nine-word are included. Replay: `python -S replay.py`.

**Order-27 construction.** If a native 27-vertex graph has independence
number at most three, a nine-word would be a triple factor in its
complement. It suffices to give vertex weights over any finite abelian group
such that every independent triple sums to zero but the total is nonzero.
Over two elements: mark an odd set S, and forbid odd independent triples.
For practical synthesis one can impose only the local triples, not
enumerate complete nine-colourings. When an actual last edge is held, it
can destroy the last odd triples while leaving a nine-word on deletion.

**Which binary designs offer a genuinely different route?** Suppose U is
the unmarked set, with clique number at most seven. Then |S| must be 1, 3,
or 17 in any such biplanar 27-vertex design. Mixed odd triples are forbidden,
so each marked vertex's non-neighbours in U form a clique: at least
|S|(|U|−7) cross edges. Also S has independence at most two, U at most
three. By Turán these edge floors come from balanced unions of two and
three cliques respectively. For |S| = 7, 9, 11, 13 their totals are
157, 160, 159, 153, above 150. For |S|≥19, the S-induced graph itself needs
ten by counting pairs, contrary to [Szeider's alpha-two theorem](https://arxiv.org/abs/2609.28102).

* For |S|=5, at least 4+75 edges are needed in S and across the cut, so U
  has at most 71 edges. Its 22-vertex K4-free complement J has at least
  160 edges. Every triangle T in J sends at most 38 and at least 37 edges
  outside T, by the 19-vertex Turán bound 120. If some sends 38, every
  outside vertex misses one triangle vertex, giving three independent
  parts indexed by the missing vertex (include that vertex in its part).
  If T sends 37, J−T is a balanced complete tripartite graph on 19
  vertices, and just one outside vertex has fewer than two neighbours
  in T. Pick a triangle in J−T avoiding that vertex; its degree sum
  in J is at least 44, so it sends at least 38. Thus J is tripartite
  and has an independent part of size at least eight, contrary to the
  hypothesis on U.
* For |S|=15, the Turán floors and Euler force a seven-clique C in U.
  Let B=U−C, of size five. An independent triple of B would receive an
  edge from each of the seven C sites (to avoid an independent four),
  forcing e(U)≥28 and total e(G)≥49+75+28>150. Thus e(B)≥4 and e(U)≥25.
  There are at most 26 edges in U, so at most one joins C to B; C is the
  only seven-clique of U. The cross total is at most 76. At least
  fourteen S vertices therefore have exactly five U neighbours, namely
  all of B. Their K14,5 has 70 edges, above the two-layer bipartite cap
  4·19−8=68.
* For |S|=17, S already requires nine. Every pair of U vertices that is
  not an edge jointly contacts all of S, and hence already behaves
  as an inequality in nine colours. Thus this case recovers the
  full virtual-clique-cover route, rather than a new chromatic mechanism.
  The 1- and 3-mark designs are the alternative; for three marks with
  this clique restriction the 24-site unmarked floor must have at most
  98 edges, so do not restart from the old 24/108 or 24/111 floors.

**Three-label alternative.** Partition the 27 sites into three banks of
distinct size residues modulo three. Allow only monochromatic or rainbow
independent triples. Give each bank independence at most three. A mixed
independent four would contain a forbidden two-from-one/one-from-another
triple, so the whole graph has independence at most three. In any triple
factor the three bank sizes would be congruent modulo three, impossible.
The geometric request is pairwise: for each site, its non-neighbours in
either other bank must form a clique in that bank. For 8,9,10 banks, at
least one of the 9- and 10-banks must *genuinely* permit an independent
triple: otherwise their 19-site union has independence at most two and
cannot be biplanar. Thus the first design should not simply use three
alpha-two banks. No order-27 witness is claimed.
