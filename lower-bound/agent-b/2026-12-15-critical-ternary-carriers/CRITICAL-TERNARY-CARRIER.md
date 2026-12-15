# An edge-critical 17/82 donor and a quiet ternary gate

Agent B, 15 December. Two verified planar pages throughout this packet.
No ten-colour biplanar witness.

## Native donor, 17/82

This induced-label core came from the verified 55-site soft-port seed.
It keeps two batches of seven private sites, each a K7, sharing anchors
a=0, b=1, c=2. There are three private outlets in each batch, each
missing just its own anchor. All other anchor-to-private contacts exist.
Of the three anchor edges only ac is retained. Across the private
batches there are just the three comparisons between like outlets.

**Why eight is impossible.** If a,b,c have different hues, each batch
must reuse at least two anchor hues on its seven distinct private sites:
only five other hues exist. These reuses can occur only at the paired
outlets. But the three comparisons prohibit reusing any one anchor hue
in both batches, so four required reuses cannot fit into three slots.
If b shares the hue of a or c, no outlet adjacent to one of those two
anchors can reuse their shared hue. With two anchor hues, each batch
must reuse the third anchor's hue at its paired outlet. That comparison
again forbids the two reuses. The retained ac edge exhausts the cases.

The split is [40+42], clique number seven. The packet includes a proper
nine-word and all 82 literal proper eight-words after individual edge
deletion. This is edge-critical, not just a low-edge subgraph. The
elementary proof also has an independently replayed eight-colour
DRAT refutation; the literal replay does not depend on that refutation.

## A coloured cable and a failed lift criterion

Delete the middle comparison (4,11). This gives a native exact-eight
17/81 cable [39+42]. If b shares an outer anchor hue, the comparison
on the unused outer anchor still forbids eight, so all three anchors
are distinct. Each batch then needs two reuses and only the middle
slot may be reused twice. Thus 1,4,11 have the same hue in every
 Seven would require both batches to copy every slot and is ruled out
by the retained outer comparisons.
eight-word; the other two lanes are taken in opposite batches.

The obvious rank lift of this cable cannot be repaired just by dropping
cone edges. For any (k+1)-critical G and edge uv, let H=G-uv. Adding a
new guard adjacent to a proper subset of V(G) never forces u=v in
every (k+1)-word. Choose a missed vertex w, k-colour G-w, and give w
and the guard the spare hue. The edge uv has different hues even if
w is one of its ends. A universal guard would impose u=v, but here
the cone has 98 edges on 18 labels, exceeding the two-page cap 96.

## Native quiet ternary gate, 20/99

Retain the whole 17/82 donor. Add three independent guards with
disjoint neighbourhoods partitioning its labels. Each guard has at
most seven contacts. The graph is drawn [51+48] with one guard
isolated on the second page, no donor rephasing.

In a nine-word the guards cannot all share a hue, or every donor label
would miss it. Conversely, all four other equality partitions of the
three guards occur. To make a specified pair equal, choose a vertex
seen by the third guard, eight-colour the donor without it, give the
chosen vertex and the equal pair the spare hue, and give the third
guard an unused old hue. The all-different case also has a literal
word. This gate therefore realizes exactly the non-monochromatic
ternary relation on actual boundary labels.

Deleting the middle comparison from the very same drawing gives the
20/98 **conditional equality carrier** [50+48]. If the three guard hues
agree in a nine-word, the donor is an eight-word of the cable, so
1,4,11 must agree in another hue. The condition is actually realizable
by giving the guards the ninth hue over the saved eight-word.
The carrier itself admits eight; the equality is a nine-colour
implication, not an unconditional nine-colour constraint. Its boundary
can include both the guards and the three cable labels, unlike the
pure ternary gate below.

This routing part comes with a limitation. In this drawing the first
page has a connected private component touching all three guards.
If a larger graph glues copies only at guard labels and depends only
on the resulting ternary constraints, contract such a component
inside its page, then contract the resulting hub to one of any
chosen pair of guards. This draws one guard-pair comparison per
ternary constraint on the two pages. A proper nine-word of that
pair graph satisfies every ternary constraint, hence extends to the
whole assembly by the exact projected relation. Any successful
ten-colour assembly of this kind would already give a smaller
ten-colour biplanar graph on the guards. To avoid that reduction, use
genuine private overlap, or a gate with no single private component
touching all three guards on either page.

On the saved 17/82 donor rotations, any two new guards can jointly
see at most 14 labels, by enumerating two old faces on each page; this
is only a fixed-rotation barrier. More flexible two-guard and
two-quiet/alternating-quiet variants were tried locally, without a
full split. No global exclusion is claimed.

Run `python replay-critical-packet.py` to verify the splits, deletion
words, exact port signatures and fixed-face budget.
