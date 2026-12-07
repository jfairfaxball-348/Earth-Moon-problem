# Find which copy equalities matter, then draw one

A physical lift can have several copies of one target label. Rather than assuming every proposed identification is colour-essential, treat the equalities as selectable constraints. Every real nine-colouring lists the copy pairs it violates. Any set of copy equalities sufficient to prohibit nine colours must hit every such list. A new colouring cuts a candidate set; when no colouring remains, prefer a sufficient set whose links can actually be drawn.

For the 45-label three-demand drawing and the 40-label shared-apex crown, **seven** named copy equalities are enough and no six are enough. The replay checks literal nine-colour words covering every choice of six equality constraints and the exact-ten quotient for the chosen seven. The construction then really reduces the drawings to **44 labels / 209 edges** and **39 labels / 180 edges**, keeping every target edge. Each smaller drawing still has a proper nine-colouring, so this removes one geometric task from each target rather than claiming a witness.

Run `python check.py` with NetworkX installed. The replay compares the original and selected quotient classes, checks the whole nine-colour words and the minimum of seven, and verifies the final two actual sheets and colouring.
