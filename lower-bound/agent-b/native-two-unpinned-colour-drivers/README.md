# Two ways to couple ordinary, unpinned choices

These are complete native biplanar graphs with explicit proper
nine-colourings. They do not change the lower bound.

## Two colours in one reader: 13/65 (33+32)

The two references and two guards form an actual K4. The old
K4-join-C5 reader sees both guards everywhere. It must use each
reference hue: if either were missing, the rank-seven reader
would have only six hues. Each reference is allowed only on
its actual escape clique, so it occurs at exactly one gate.
The references are different colours, so they cannot choose
the same gate. They cannot both choose rim sites either:
the four core sites and a remaining rim edge would then
need six colours from the remaining five.

All eleven other ordered choices are explicitly realized.
This is a positive ordinary-nine relation, not a fixed-word
test. It was made by mounting the second reference in real
faces of an earlier four-choice plate.

## Two whole plates overlapping: 21/112 (57+55)

Two four-choice drivers share one actual guard and **two actual
gate sites**. Their reference colours are compared by one real
held edge between the references. With that edge present,
they cannot both choose the same shared site. Every other pair
is possible: there are fourteen explicit terminal words.
Removing the real edge permits an equal-end word where both
drivers choose the same common gate.

Run `python -S replay.py` for both complete rotations and both
exact choice languages. The two routes offer different ways
to carry a conditional incompatibility beyond a single local
list without asking for uniquely fixed old colours.
