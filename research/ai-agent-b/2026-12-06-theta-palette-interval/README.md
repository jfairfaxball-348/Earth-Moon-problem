# Parallel paths cannot make a full clique-expansion witness

Let a simple quotient consist of any number of internally
vertex-disjoint paths between two distinct terminals, with
arbitrary positive bank sizes. A biplanar full clique
expansion of this quotient is nine-colourable. This
includes nonouterplanar quotients like K₂,₃. It is not a
claim about arbitrary substitutions or nested networks.

## Terminal overlap along a weighted path

Fix a target number k of colours and one palette Y of
size b at the final terminal. At a path position with
bank size a, a palette of size a is specified up to
permuting within and outside Y by its overlap j with Y.
Its possible overlap values lie between max(0,a+b−k)
and min(a,b). Consider the adjacent position with size c
and overlap h. There are disjoint palettes with these
sizes and overlaps exactly when

    a+c+b−k ≤ j+h ≤ b.

The upper bound lets their Y-parts be disjoint; the lower
bound lets the two parts outside Y be disjoint. For a
given palette on one side, permutations that preserve Y
show that these inequalities are sufficient to choose a
palette on the other side and extend an existing path
colouring.

Start from the final terminal with the interval [b,b] and
move backwards. If the next interval is [L,U], the preceding
interval is

    [a+c+b−k−U, b−L] ∩ [max(0,a+b−k), min(a,b)].

If the interval is empty, or an adjacent clique is larger
than k, the path fails. Thus all feasible overlap values
for the two terminals form an integer interval.

## Parallel paths

Every pair of paths forms a cycle, whose bank expansion
is a subgraph of the whole. By biplanarity and the
[weighted cycle result](../2026-12-06-cycle-clique-expansions-closed/README.md),
that cycle has a proper nine-colouring. Its two path
intervals therefore intersect. Pairwise intersecting
intervals have a common integer point. Fix both terminal
palettes at that overlap, and align each path colouring to
them by one permutation of the colour names. There are
no other shared vertices or cross-edges, so the individual
path colourings now glue into a single proper
nine-colouring. The one-path case is the ordinary
greedy path palette rule.

Run `python3 verify.py` for exact bitset checks of the
interval recurrence against literal palettes.
