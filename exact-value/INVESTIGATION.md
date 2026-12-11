# Permutation coverage of planar colouring spaces

Fix labelled Earth and Moon graphs $E,M$ of the same order $n$. A partition is proper if all its blocks are independent. Write $C_k(P)$ for proper unlabelled partitions into at most $k$ nonempty blocks. For an alignment $\pi$ from Moon labels to Earth labels, let $F_k(\pi)=|C_k(E)\cap\pi C_k(M)|$. The simple union is $k$-colourable precisely when $F_k(\pi)>0$. Edges present on both pages impose a single ordinary inequality. Removing a duplicate from one page preserves the union. In the census code the stored permutation maps Earth labels to Moon labels, the inverse convention. Inversion bijects the two enumerations.

## Exact group action and an integer coverage test

Let $\lambda$ be a block-size profile with $m_d$ blocks of size $d$. Its orbit under $S_n$ has size $N_\lambda=n!/h_\lambda$, where $h_\lambda=\prod_d(d!)^{m_d}m_d!$. A stabilizer permutes the elements of each block and permutes equal-size blocks. For $P,Q$ of the same type choose $gQ=P$. All maps sending $Q$ to $P$ form the coset $g\,\mathrm{Stab}(Q)$. For different types this set is empty. The union of all such cosets for admissible pairs is exactly the covered set. Overlaps count the different choices of common partition for the same alignment.

Let $a_P(\lambda)$ count proper partitions of $P$ of type $\lambda$ with at most $k$ blocks. For uniform $\pi$,

$$\mu=\mathbb E F_k=\sum_\lambda\frac{a_E(\lambda)a_M(\lambda)}{N_\lambda}.$$

Each fixed pair of type $\lambda$ matches with probability $1/N_\lambda$. Thus $\mu<1$ implies a missed alignment. Also $a_E(\lambda)+a_M(\lambda)>N_\lambda$ for any one profile implies complete coverage by pigeonhole. These profile counts are the coefficients of the chromatic symmetric function in the augmented monomial basis. [Stanley, Proposition 2.4 and Figure 1](https://sites.math.washington.edu/~billey/classes/Hopf.algebra/bulletins/stanley.1995.pdf)

For the second moment, let $\Omega$ run over diagonal $S_n$-orbits on **ordered pairs** of partitions, allowing equal members. Write $b_P(\Omega)=|\Omega\cap C_k(P)^2|$. Each fixed pair of objects in the same orbit matches with probability $1/|\Omega|$, so

$$\nu=\mathbb E F_k^2=\sum_\Omega\frac{b_E(\Omega)b_M(\Omega)}{|\Omega|}.$$

Equivalently, the orbit of an ordered pair is determined by the block-intersection matrix up to independent row and column permutations. An isomorphism of matrices lifts to a vertex bijection by independently matching each intersection cell. Exchanging the two partitions is a separate operation.

Let $d$ be the smallest size of a double coset $\mathrm{Aut}(E)\pi\mathrm{Aut}(M)$. The function $F_k$ is constant on each such double coset. When $\nu>0$, Cauchy–Schwarz applied to $F_k\,\mathbf1_{F_k>0}$ bounds the number of missed alignments by

$$U=\left\lfloor n!\left(1-\frac{\mu^2}{\nu}\right)\right\rfloor.$$

Hence $U<d$ proves complete coverage. If $\nu=0$ every alignment is missed. All arithmetic used for the threshold test is exact. The minimum is over double cosets of alignments, distinct from the orbits of partition pairs used to obtain $\nu$.

## Controls and an exact census

Let $A=C_4\sqcup K_1$ and let $B$ be the three-leaf star with one edge subdivided. The first layers $\overline A,\overline B$ are planar graphs on five vertices, as is the common second layer $A$. Both complements have exactly the same stable-partition inventory. The two original graphs are triangle-free and each has four edges and two disjoint pairs of edges. The three supported profiles are $1^5$, $2\,1^3$ and $2^2\,1$, with counts 1, 4 and 2. This is Stanley's five-vertex chromatic symmetric collision, used here as an alignment test.

| Planar pair | $k$ | $\mu$ | $\nu$ | Smallest double coset | $U$ | Actual missed / total |
|---|---:|---:|---:|---:|---:|---:|
| $\overline A,A$ | 4 | 46/15 | 54/5 | 8 | 15 | 8 / 120 |
| $\overline B,A$ | 4 | 46/15 | 172/15 | 8 | 21 | 0 / 120 |
| Two perfect matchings on four vertices | 2 | 4/3 | 2 | 8 | 2 | 0 / 24 |

A failure on five vertices requires a complete union. The first row attains it on precisely the eight automorphisms of $A$. The second row would require $A\cong B$. Pair-orbit information distinguishes the two second moments, but its numerical coverage bound is too weak for the second row. On the matching control the moment test does prove complete coverage. The checker independently compares the orbit sums with direct enumeration. [Orbit calculations](orbit_controls.py) · [Full histograms](certificates/orbit_controls.json)

For the repository's 11-vertex Sulanke split, the first layer has 5,832 proper unlabelled partitions across all block counts and the second 8,453. Each has trivial automorphism group. Every one of the $11!=39,916,800$ labelled alignments was included. [Input](../validation/sulanke.json) · [Exact moment numerators and counts](certificates/sulanke_census.json)

| $k$ | $F_k$ at identity | Minimum | Maximum | Missed alignments | Moment upper bound $U$ |
|---:|---:|---:|---:|---:|---:|
| 8 | 0 | 0 | 5,512 | 1 | 9,384,191 |
| 9 | 5 | 5 | 5,802 | 0 | 7,751,177 |
| 10 | 10 | 10 | 5,831 | 0 | 7,399,432 |
| 11 | 11 | 11 | 5,832 | 0 | 7,373,127 |
| 12 | 11 | 11 | 5,832 | 0 | 7,373,127 |

**The identity is both the unique alignment needing nine colours and the unique alignment with disjoint original edge sets.** Thus conditioning on disjointness for these two particular pages changes the fraction needing nine from $1/11!$ to one. At the opposite extreme a checked alignment places every Moon edge in Earth, attaining all of Earth's admissible partitions simultaneously. The identity values follow from the five edges and five two-edge matchings in the complement of the displayed union, which is a five-cycle with six isolated vertices. [Independent checks and containment map](check_alignments.py) · [Labelled witnesses](certificates/padding.json)

The full second moment distinguishes the scales of variation here, yet even at $k=9$ the resulting upper bound permits millions of failures while the exact minimum is five. This is a limitation of this moment inequality on these pages. The Euler bound establishes positivity at twelve for planar pairs of every order. The rows for nine through eleven concern one fixed pair.

### How to verify the census

1. Enumerate Earth's stable partitions by visiting labels in order and either joining an existing independent block or starting the last block. Every unlabelled partition has a unique history. Encode its required nonedges as a bit mask on Earth's 29 nonedges.
2. Partition all bijections by the set of five Moon images of the first five Earth vertices, then permute those five and the remaining six. This visits $\binom{11}{5}5!6!=11!$ assignments. Each mask contains exactly the Earth nonedges which are also Moon nonedges under that assignment.
3. A partition counts iff its required mask is a subset of that alignment mask. A subset-sum transform accumulates the counts for at most eight, exactly nine, and exactly ten blocks. The all-singleton partition supplies the final term. Chunking the mask leaves the same subset sums. The integer fields are checked for carries before the transform. The first moment at every $k$ is checked independently from the two profile inventories. For the single-pair profile, the ordered-pair orbit calculation distinguishes identical, incident and disjoint nonedges and independently gives second moment $14891/55$. [Full census](sulanke_census.py) · [Orbit check](orbit_controls.py)
4. A separate standard-library search prunes any partial alignment whose known common nonedges already contain three disjoint edges, a triangle and a disjoint edge, or a four-clique. These are precisely the nonsingleton block patterns saving three colours. All completions inherit the saving. The prefix counts discharge 39,916,799 alignments. The sole remaining leaf is the identity. A separate edge-by-edge packing search verifies uniqueness of the disjoint alignment. [Independent replay](check_alignments.py)

## An exact rare-failure law

**Theorem.** Pad each of these two specific Sulanke layers with isolated vertices to a common order $N\ge11$. Exactly $(N-11)!$ of the $N!$ alignments fail at eight colours. The missed fraction is $1/(N)_{11}$, the reciprocal of the falling factorial $N(N-1)\cdots(N-10)$.

An alignment specifies a partial bijection between the two sets of eleven original labels. Complete this partial bijection to one between the original sets. The partially glued union maps homomorphically to the completed union by identifying the newly matched Earth-only and Moon-only vertices. Every edge belongs to a layer on which this map is injective. Isolated padding vertices can map anywhere. A proper colouring of any completion therefore pulls back.

If the partial bijection has any nonidentity completion, the independent coverage check supplies an eight-colouring. When two or more labels on each side remain unmatched, at least two completions exist. The only further case is the identity on ten labels with the remaining active label present separately in the two layers. For each of the eleven choices a checked twelve-vertex word gives an eight-colouring. Thus failure occurs exactly when all eleven original labels match themselves. The padding labels may then be bijected arbitrarily, giving the stated count. [Eleven split-vertex words](certificates/padding.json) · [Checker](check_alignments.py)

This gives explicit instances of every order whose coverage approaches one and for which a specified adversarial alignment still fails. For a stronger general statement, start with any failing aligned pair of order $s$ at a fixed $k\ge4$. Pad both sides with isolates. If the active supports meet in at most $k-3$ vertices, choose four-colourings of the separate supports, match the colour of one shared vertex, and give each remaining shared vertex a distinct fresh colour. Disjoint supports are immediate. Hence failure requires overlap at least $k-2$. A union bound over the $(k-2)$-subsets gives failure probability at most $\binom{s}{k-2}^2/\binom N{k-2}$ whenever $N\ge k-2$. The original failing alignment persists. For $k=9,10,11$ this last statement is conditional on the existence of a counterexample.

## Prior work and scope

Boutin, Gethner and Sulanke already studied graphs of the form $H\cup\pi H$ for planar $H$. Their Proposition 2 shows that every thickness-two graph embeds as a subgraph of such a graph. Their result permits overlap, and they separately discuss edge-disjoint copies. Our 505-vertex counterexample is in their edge-disjoint subclass. The present census fixes the two literal pages of the repository split. [Primary paper, Section 2](https://academics.hamilton.edu/mathematics/dboutin/ThicknessTwo.pdf)

The earlier repository investigations treat equality quotients for fixed exterior colours, failure of a prescribed Kempe repair, and simultaneous extension. The results here concern all alignments of specified entire colouring spaces, unrestricted homomorphisms into biplanar targets, and all four-colour partitions of two rigid triangulations. Literature attribution is established for the ingredients cited here. Priority for the derived obstructions is unverified. [Equality quotients](../research/S009_SIMULTANEOUS_COLOURS.md) · [Kempe lock](../research/S004_KEMPE_LOCK.md) · [Upper-bound starting mathematics](../upper-bound/START_HERE.md)
