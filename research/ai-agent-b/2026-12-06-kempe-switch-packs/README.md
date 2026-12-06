# Disjoint two-colour switches around three-carrier K8 grafts

These 28 labelled bases each have two planar pages, a distinguished $K_8$, and a proper nine-colour assignment. For each base, a pack of disjoint colour pairs gives at least $2^{15}$ proper partitions into at most nine colour classes. The exact best exponents **within this switch construction** range from 15 to 19. These are palette lower bounds, not claims that any of the bases need ten colours.

## A switch-pack bound

Fix a proper colouring using all $k$ labels of a graph with $n$ vertices and $m$ edges. For a pair $i,j$, write $c_{ij}$ for the component count of its induced two-colour graph, with isolated vertices included. Swapping those two labels separately on each component preserves properness. Up to exchanging the pair labels, this gives exactly $2^{c_{ij}-1}$ partitions of their vertex union. The construction permits one of the labels to become unused.

Packs use disjoint pairs. Each pair has a fixed vertex union, so colours from different paired groups cannot share a class, and the choices multiply. Thus a pack $M$ gives $2^{\sum_{ij\in M}(c_{ij}-1)}$ distinct proper partitions. If the graph contains a designated $K_8$ and $k=9$, each partition can be relabelled uniquely as an assignment with the eight prescribed clique labels and the spare label (possibly unused).

Summing the elementary bound $c_{ij}\ge |V_i|+|V_j|-e_{ij}$, where $e_{ij}$ counts the edges between the two classes, gives
$$
 \sum_{i<j}(c_{ij}-1) \ge (k-1)n-m-\binom{k}{2}.
$$
For nine labels, a uniform random matching of four label pairs includes each of the 36 possible pairs with probability $1/9$. Consequently the best pack exponent is at least
$$
 \max\{0,\lceil(8n-m-36)/9\rceil\}.
$$
Two planar pages give $m\le 6n-12$ for $n\ge3$, so the bound is at least $\max\{0,\lceil(2n-24)/9\rceil\}$ in that setting. The fixture replay uses the actual component counts, which are stronger.

## Check a whole pack without enumerating colours

Give each component of a paired two-colour graph one bit that says whether to switch it. An added edge whose endpoints lie in different pair groups cannot be monochromatic. In one group an added edge between different components asks that their bits differ if its endpoints originally agreed in colour, and match otherwise. Inside one component, whether the edge is monochromatic is unchanged. Unpaired labels never change. Thus extension **within this pack** is exactly a parity-consistency check, followed by an explicit proper-colouring check. Failure of this check is not evidence of non-nine-colourability: other palettes may work. This search arm tests such packs before a general colouring solve.

## Replay

Run **python verify.py** with NetworkX to check the 28 literal page pairs, clique labels, nine-colour assignments and exact maximum pack weights independently, by enumerating the 945 four-pair matchings of the nine labels. **python kempe_pack_oracle.py** checks 1,904 small parity systems against explicit component-flip enumeration. The compressed fixture file contains only labelled graph and colour data.
