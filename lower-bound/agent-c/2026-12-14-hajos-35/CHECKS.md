# Coverage and replay

These checks support the [counting theorem](README.md). They assume the minimal construction and the terminology there. Graphs are finite and simple. Every deletion counted in a node is an edge of that node. A true or false twin transposition is used only if it preserves all adjacencies to the other sites.

## Common routines

The three source files include [ending.hpp](../2026-12-14-hajos-chain/ending.hpp), hence the earlier [four.cpp](../2026-12-13-hajos-four/four.cpp) and [three.cpp](../2026-12-13-hajos-parents/three.cpp), with the previous executables' entry points disabled. The enumerators use the following proved tests.

* A nine-clique, a [seven-clique with three common neighbours](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md), [split terminals](../../agent-b/2026-12-10-split-terminal-square/README.md) or a violation of the two-layer Euler bound excludes a graph. The split-terminal test finds a six-clique and two nonadjacent tips in the common neighbourhood of a nonedge, both complete to the six and joined there by a path avoiding the six.
* The local test finds every nine-clique missing a pair by enumerating seven-cliques in its common neighbourhood. It checks seal intersections and the [classification of frames sharing a gap](../2026-12-13-hajos-four/STARS.md). Each recorded nine-site support is a nine-clique missing the sealed pair. Other seals are explicitly inserted on full supports when the loss counts require them.
* [Exterior identification](../2026-12-13-hajos-four/README.md#reduction-and-a-further-use-of-sealing) at a sealed pair keeps the exterior, identifies the tips and retains one other support vertex. The one-hinge argument guarantees biplanarity of this graph in a positive case. Testing these graphs requires no assumption about a shared planar embedding.
* A full one-join graph is $F_t$ on $19-t$ sites, formed at root 0 with gaps 01 and 02, bridge 12 and $t$ shared interiors. The two tails are private, since otherwise a missing mark returns. For two joins the full prefix is
$$
 U=(F_t-ud)\cup(Y-u\ell)\cup\{d\ell\},
$$
with $Y$ a ten-clique. The routine `twoParents` tries every directed mark $ud$, every admissible $\ell$ (old or fresh) and every choice of the other eight sites of $Y$ up to twins. Here $d$ is outside $Y$. A mark restored in the output or a ten-clique shortens the construction. This routine keeps orders permitting at most three additional losses by Euler. Our only four-loss use is at order 28, with no extra overlap and 133 edges before the four losses. All these pure two-join prefixes pass the preliminary Euler test.
* To enumerate labels up to transpositions, take the first unused member of each twin class, leaving previously specified labels fixed. For an unordered edge one can take the earliest unused members required in each class and then sort its ends. If prior labels are repeated, keep them fixed. A representative of the full graph suffices even if a transposition changes its earlier decomposition. One may construct that same graph using the fixed decomposition and attach the later pieces to the chosen labels. For order 35 any alternative representation at the same join counts obeys the same necessary restrictions. The extra audit below avoids symmetry on the lost edges altogether in two local checks.

## Local checks

[local.cpp](local.cpp) computes the following. Counts are after the stated filters, not assertions of existence of planar layers.

1. On $F_1$, try all unordered triples of edges. All three losses are sealed because two cannot suffice. After clique, split-terminal, seal, frame and exterior tests, all 33,705 remaining labelled triples have at least five ends. For one of the three gaps a recorded nine-site support meets the union of the other two in at most one vertex.
2. At order 24 use `twoArms` with the full local and exterior tests for two deletions. This preserves both directions of the first loss, up to twins. We do not need to discard prefixes merely because they contain a one-join subgraph. All 44 remaining records have disjoint losses. No four-set passes the [four-contact test](README.md#new-local-bounds).
3. At order 26 try two ordered, oriented losses and an unordered third. All three are sealed by the [cost-three double-deletion bound](../2026-12-13-hajos-four/COST.md#cheap-nodes-with-two-deletions). At least one of them must hit $F_t$, as $F_t-ud$ alone is impossible. If exactly one does, that loss and $ud$ are both sealed on $F_t$. All 1,510 remaining records have six distinct ends.
4. For the two pure one-join children at four common sites, each $F_0$ loses its oriented mark, the shared extra and another extra. These are disjoint within each side. Each gap is sealed there by double-deletion resistance. Choose all possible fourth common sites beyond the root and shared extra, and apply the four-contact test. There are 108 oriented side records. For every ordered pair of records, match the roots, align the shared extra both ways, match the fourth sites and assign distinct fresh labels elsewhere. Insert the surviving bridge. Distinct tails and missing marks leave 21,240 matchings, of which 17,960 pass through the local checks. Exterior identification excludes every one.
5. In the pure two-join child with four deletions the oriented mark is $xb$, the two shared extras are $pq,pr$ on the three nonroot shared sites, and the other extra is arbitrary. Here $b$ cannot be one of $p,q,r$, since the sibling clique would restore $xb$ in the full parent. The losses have at least six ends by the [pure four-deletion argument](README.md#four-deletions-at-zero-cost). All four are sealed, since a pure node with two joins resists any three deletions. After clique and split-terminal checks 2,340 markings remain. Local and exterior tests exclude them before the sibling needs to be added.

**Second enumeration.** [direct.cpp](direct.cpp) lists all nine-cliques of every full two-join prefix at orders 24 and 26. A necessary condition is that the losses hit all these cliques. At order 24 it tries every unordered pair of edges, checks the surviving pairs for disjointness and retries the contact test using each edge as the mark in both directions. There are 478,714 pairs hitting all nine-cliques and 1,578 after filtering. At order 26 a nonmatching triple contains an incident pair. Try each such pair and intersect all nine-cliques it misses. Both ends of the third edge must belong to the intersection, or may be arbitrary if no clique was missed. All 2,379,136 resulting tests fail. This last number counts a triple once per selected incident pair.

## Order 35

At this point the [all-order reduction](README.md#reduction-at-the-last-two-joins) forces the four-join chain, with
$$
 A=(U-xb)\cup(V-xc)\cup\{bc\},\qquad
 H=(A-f)\cup(Z-rs)\cup\{as\},\qquad f=ra.
$$
Here $U$ is the two-join prefix above, and $V,Z$ are ten-cliques. Put $k=|U\cap V|$ and $h=|A\cap Z|$. We already know $h=5,6$. The [earlier chain restriction](../2026-12-14-hajos-chain/README.md#the-chain) gives three distinct losses $xb,f,e$ on $U$. Moreover $xb$ is in $F_t$ or $(x,b)=(d,\ell)$, $f\ne bc$, $b\notin V$, $a\notin Z$, and $e$ is disjoint from $f$ and $rs$. At this join count the [stronger substitution rule](../2026-12-13-hajos-leaf/README.md#projection-and-missing-marks) prevents any earlier mark from occurring in $H$ and excludes any shorter constructible subgraph in a full prefix, regardless of identification cost.

If $V$ lacks $f$, it must contain $e$ to avoid a nine-clique. Then the frames on $V,Z$ share $e$, forcing $h\ge8$. So **$V$ supplies $f$ too**, and $U\cap V$ contains $x,r,a$. If $x$ equals $r$ or $a$ then $V$ must also lose $e$ to avoid a nine-clique, giving at least four shared sites. Hence $k\ge3$. Since $U$ needs cost at least two even with three losses, $k\le6$. The order equation is $|U|=15+k+h$.

When $k=3,4$ and $V$ lacks $e$, the frame on $V$ seals $f$ even after dropping $x$. This leaves at most three sites in $U$, forcing $U-\{xb,e\}$ biplanar by restoration of $f$. Thus $|U|\le24$. If $V$ contains $e$, all four ends of $f,e$ are common, so $k=4$ and $x$ is one of them. Dropping $x$ from $V$ seals the other extra and requires its restoration in $U$. The two losses then remaining in $U$ meet at $x$, impossible at order 24 by the local check and at order 25 by the cost bound. The exact possibilities to check are therefore

| Prefix order | $(k,h)$ |
|---:|---|
| 23 | (3, 5) |
| 24 | (3, 6), (4, 5) |
| 25 | (5, 5) |
| 26 | (5, 6), (6, 5) |

### Assembling the graph

[order35.cpp](order35.cpp) enumerates the two pieces and aligns their labels.

* **Smaller prefixes.** Start from the [double-deletion catalogue](../2026-12-13-hajos-four/README.md#complete-enumeration) for $U-\{xb,e\}$ at orders 23 and 24. It is regenerated in the checker. There are 628 choices after the mark tests. Try every directed $f$ in the remainder disjoint from $e$ and avoiding $b$, up to twins fixing the earlier labels. This gives 37,084 records after local tests.
* **Larger prefixes.** At orders 25 and 26 start with all two-join prefixes. Mark $xb,f$ in order with orientations and then $e$ unordered. Check both nine-cliques of $Y-u\ell$ are hit and at least one loss is in $F_t$. These tests and the marking restrictions leave 6,533,331 records. The nine-clique test leaves 1,179,376. All three losses are sealed on $U$ by its cost. As in the local test, if there is just one loss on $F_t$ beyond $ud$, include the two seals there. After the remaining tests there are 25,264 records.
* **Endings.** Take $Z$ on 0 through 9 with $r=0,s=1,e=23$ (the pair of labels 2 and 3). Choose $V$ by membership on the first four sites, count on the other six, and fresh sites. Choose $x,c$ in $V$, $a$ outside $Z$, $b$ outside $V$, allowing fresh labels. Keep $f$ in $V$ and $|V\cap Z|\le6$. Enforce the missing marks $xc,rs$ even if the cliques overlap, allowing the marks to coincide. The ending contains the union of the cut cliques with $f,e$ removed, $as$, and $bc$ **only if $bc\ne e$**. It retains $b$ as a label even if isolated. Reject restorations, Euler violations and local obstructions. This gives 114 endings.
* **Alignment.** Take both bijections on $e$ and fix the correspondences on $x,b,r,a$. Require consistent equality patterns and injectivity. Choose the ending sites $O$ that are in $U$, including all those fixed labels. Require
$$
 |O\cap V|=k,\qquad |O\cap(Z-V)|=h-|V\cap Z|.
$$
  The size of $O$ is also fixed by the union order 35. For larger prefixes $U$ seals $e$, hence $U$ meets $Z-r$ in at least four sites and also contains $r$. Thus $|O\cap Z|\ge5$ and at $h=5$ every site of $V\cap Z$ is in $O$.

For each larger-prefix support $W$ sealing $e$, require at least four sites in each of $Z-r,Z-s$ and at least five in $Z$ if $W$ is a nine-site seal. For a seal of $f$ require at least three in $Z$ across $as$. When $V$ lacks $e$ it is a frame, so apply the four-site and five-site tests to $f$ against $V$ as well. A seal of $xb$ needs three sites in a support sealing $xc$ **when $bc$ survives**. Use $V$ if it is a frame, otherwise use $V\cup Z$. In the latter case $(V-f)\cup(Z-rs)\cup\{as\}$ is a one-join graph with $xc,e$ removed in the ending, so it seals $xc$. The check is skipped for a deleted bridge. During matching, count every unassigned contact as still possible.

The fast build uses the bound $m_D(O)\ge6|O|-12-d(L)-d(D)$ for the prefix $L$ and ending $D$. The number of duplicate edges is at most $m_D(O)$, which proves the bound. Select subsets up to twins within the three regions $V-Z,Z-V,V\cap Z$ with mandatory labels fixed. For each unassigned site take one currently unused representative per twin class of $L$. The **audit** build omits that Euler prefilter and the early local test on the smaller prefixes. It enumerates every eligible submask, reverses the order of free sites, and tries every injection without the two final twin reductions. Both builds enforce the contact tests above.

Assign unmatched labels fresh, rebuild the union and test for restored marks, negative total deficit, a nine-clique and split terminals.

| Prefixes | Completed matches, fast | Completed matches, audit | Surviving unions in either |
|---|---:|---:|---:|
| 23 and 24 | 328 | 709,520 | 0 |
| 25 and 26 | 201,208 | 12,851,840 | 0 |

This is exhaustive under the proved restrictions. The initial exploratory enumeration without the contact filters was stopped and is not used as evidence.

## Replay

From this directory, use a C++20 compiler with assertions enabled. No new SAT solver runs or remote jobs are needed. The [previous chain replay](../2026-12-14-hajos-chain/README.md#replay) and the earlier linked theorems supply the dependencies.

~~~sh
work=$(mktemp -d)
for file in local direct order35
do
    g++ -std=c++20 -O3 "$file.cpp" -o "$work/$file" || exit 1
    "$work/$file" || exit 1
done
g++ -std=c++20 -O3 -DAUDIT35 -fsanitize=undefined -fno-sanitize-recover=all order35.cpp -o "$work/audit"
"$work/audit"
~~~

The checkers assert the critical counts and zero-survivor conditions. The audit was also run on the two local programs with undefined-behaviour sanitisation. With aggressive inlining GCC 15 can warn about subscript 64 in the inherited `G::clique9`. Its bit scan is reached only for a nonempty mask, since the requested clique size is positive and the loop requires at least that many bits. The masks use fewer than 40 sites here. The sanitised replays passed.
