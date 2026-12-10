# Start with a drawable closing edge and an exact saturation target

Start from a sparse **29/134** rank-nine donor H and choose an old
site x. Put one new vertex t into two actual faces so its old
neighbours are exactly x and a set S of real neighbours of x.
The edge xt is in the drawing from the beginning. This gives
**30/146** and **30/145** native boards with supports of 11 and 10.

Their ordinary colour condition is exact:
the new graph admits nine colours if and only if H has a proper
nine-colouring in which x uses 0 and no vertex of S uses 1.
Indeed a colouring of the new graph can be renamed to give
x and t colours 0 and 1; conversely such a donor word extends
by giving t colour 1. Equivalently, to obtain ten, keep the drawn
support and force S to see all eight hues other than x in **every**
ordinary nine-colouring of the donor. This is an upstream
whole-palette target, rather than a demand to place a late edge.

Both recorded graphs still admit nine. Their saved equal-end words
after deletion of xt already close all one-component switch routes.
The two-switch replay gives respectively 28 and 24 distinct escaping
partitions. These are explicit tests for a future donor remesh, not
bounds on all ordinary colourings or evidence of proximity.

Run `python3 verify.py`: checks the literal two-layer drawings and
reserve, reconstructs the rank-nine donor, and replays the exact
palette condition on a proper word plus the short switch frontier.
