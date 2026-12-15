# One shared middle body, two central flags and a real comparison

Agent B, 15 December. Use the same two real outer wings as the
44-site hybrid, but place the alternate-quiet 23/116 double cover
in the middle. The rank-nine old middle is still the full
17/82 donor before the cuts. Both central triples separately
cover all 17 old sites. Cut middle edges (0,13) and (1,7); put
the bridges (0,25) and (7,37) on page 1. The flag order is left
pair, first central triple, second central triple, right pair.

- **47/236 [123+113]**: exact 13 ordinary-nine flag states.
  With both outer flags on, neither central flag can turn on.
  If both central flags turn on, their hues agree.
- **47/237 [124+113]**: draw the single real guard comparison
  (17,20) on page 0. It now rejects every state with both
  central flags on. Exact **10** flag states remain. The
  donor-far receiver relationship is genuine: the two
  compared guards belong to separate independently covering
  triples on the *same* private middle.

Both are K8-free and exactly nine, with each listed state
witnessed by a literal word and both planar rotations saved.
Their two-page Euler slack is 34 and 33. No ten-colour witness.

## Why these are the exact exclusions

A single central activation removes one hue from the old
middle. When both outer flags are on, their cut equalities
disallow either alternative for a middle with at most eight
colours, by the earlier wing argument.

If both central flags are on in different hues, the entire
old middle avoids two hues. It has at most seven colours.
But its left and right private seven-cliques must each use
all seven. In the old body after cuts (0,13) and (1,7),
anchor 2 still misses only site 5 in the left clique and
site 12 in the right clique. Thus it must share the hue of
both. The actual edge (5,12) forbids that. Consequently
the two active hues coincide. This is a *local conditional
hue transfer*, not a requirement to share every guard hue
nor to cover any graph edge virtually. The actual (17,20)
comparison turns it into a native NAND. Literal words prove
no stronger exclusions in the tables.

Run `python replay-hybrid-two-middle.py` with NetworkX.
It checks the body and guard mounts, both rotations,
the surviving K7-based obstruction, and every displayed
word. The older source and outer-wing rank arguments
are as in the preceding packet.
