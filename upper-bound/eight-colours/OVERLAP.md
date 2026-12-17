# An eight-clique and a seven-clique meeting in four vertices

**Claim.** In a vertex-critical twelve-chromatic graph without a
nine-clique, no eight-clique and seven-clique can intersect in exactly
four vertices if all eleven vertices in their union have degree at
most twelve. Edges between the two private parts are allowed. There is
no bound on degrees elsewhere.

This is also a special case of
[Cranston and Rabern, Lemma 12](https://arxiv.org/pdf/1305.3526#page=15)
on joins with a clique of order at least four. The elementary
proof below extends the type of list argument used for
[two eight-cliques](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md).
The disjoint-palette case needs a different step because the two
private list sizes can now sum to exactly eleven.

Write $C$ for the common four-clique, $A$ for the four private
vertices in the eight-clique and $B$ for the remaining three. Fix
an eleven-colouring of the exterior and remove the colours used by
exterior neighbours from each list. Write $d_\times$ for degree
across $A,B$. The list sizes on $C,A,B$ are at least

$$
 9,\qquad 6+d_\times,\qquad 5+d_\times
$$

respectively. Each private vertex has at least three more colours
than its degree among the private vertices. **Any** proper partial
colouring of $A\cup B$ can therefore be completed there greedily.

## A pair can repeat a colour

Suppose two nonadjacent private vertices $a,b$ have a common
colour $c$. Give them both $c$. The seven private vertices now
need at most six colours. Each common vertex retains at least
three choices. By Hall, it suffices that one retains four.

Fix one common vertex $v$. If it has at least ten colours we are
done. Otherwise let $d,e$ be the two colours missing there. If
$c$ is one of them, or any other uncoloured private vertex can
use one of them, ensure that such a colour is used. This leaves
at least four choices at $v$.

The last possibility is that all five remaining private vertices
miss both $d,e$. They cannot form a clique, since together with
$C$ that would give nine. An opposite nonadjacent pair among them
has lists of sizes at least six and five inside a palette of nine.
So it can repeat a colour different from $c$. This leaves at most
five private colours, enough to finish $C$.

## No pair can repeat a colour

Some opposite nonedge exists by the clique bound. Its two lists
must be disjoint and hence have sizes exactly six and five. Both
ends have cross degree zero. Applying this observation across all
their opposite nonedges shows that $A,B$ are anticomplete with
uniform complementary palettes of sizes six and five.

Choose two colours uniformly from each palette, independently, to
leave unused by the private cliques. Let $U$ be the four unused
colours. For a common vertex $v$ let $M_v$ be its original set of
at most two missing colours. The residual lists are $U-M_v$, each
of size at least two. Hall failure requires at least one of these
events.

* One colour in $U$ belongs to all four missing sets.
* Some three of the missing sets equal the same two-set contained in $U$.

The first event has probability at most $2(2/5)=4/5$ by a union
bound. At most one two-set can occur three times. The chance of
containing it is at most

$$
 \max\left(\frac1{\binom62},\frac1{\binom52},
           \frac26\frac25\right)=\frac2{15}.
$$

The sum is $14/15<1$. Some choice of $U$ permits the common clique
to be coloured, completing the contradiction. A separate
[enumeration](palettes.py) checks every ordered quadruple of
two-element missing sets and the actual choices of $U$. Smaller
missing sets can be enlarged to two.

## A useful formulation

Given a triangle $F$ disjoint from an eight-clique $K$, at most
**three** vertices of $K$ can see all of $F$ under these degree
and criticality hypotheses. Otherwise take any four such vertices
together with $F$ as the seven-clique. This is used in the
[exchange argument](ESCAPE.md).
