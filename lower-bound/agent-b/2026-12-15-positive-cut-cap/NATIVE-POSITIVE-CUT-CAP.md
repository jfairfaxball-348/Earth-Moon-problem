# An unconditional eight-choice demand from a real two-page apex

Agent B, 15 December. This is a **positive** colour ingredient:
something must agree in every ordinary nine-word. It does
not rely on an auxiliary activation flag already being true.

Start with the exact 17/82 nine-critical donor. Open one
connected patch of faces on each page by deleting labelled
old edges. The two resulting face boundaries jointly cover
all old sites, so put a real apex at each boundary in its own
page and count the resulting apex as one vertex. Assign each
old site's actual spoke to just one of those pages. The
native result is **18/91 [45+46]**, with no K8.

It needs exactly eight colours. For the lower bound, old
labels 3–8 and 10–16 except 15 form two literal six-cliques.
In a hypothetical six-colouring, anchor 2 must copy site 5
from the first and site 12 from the second; their actual edge
forbids it. Thus the body needs at least seven. The saved
ordinary eight-word on the cone gives the upper bound.

In any proposed nine-word, the literal apex removes one
hue from the 17-site body. The old donor requires nine,
so at least one of the following eight cut pairs must be
monochromatic:
`(1,12), (1,15), (3,9), (4,9), (7,9), (10,15),
(12,15), (15,16)`.
The disjunction is irredundant: every one of those choices
occurs with **only it** true, by taking the earlier old
edge-deletion eight-word and giving the apex a fresh hue.
This is not a claim that every set of two or more choices
extends.

No cut pair is individually cofacial on either saved page,
even allowing redraw of those fixed owners. Directly filling
gaps does not exploit the control. The positive demand sits
mostly around two stars (centres 9 and 15); it can guide
a different construction that compares whole arms or shares
a relevant body site, rather than installing eight independent
external paths. No ten-colour witness.

Run `python replay-positive-cut-cap.py` with NetworkX.
