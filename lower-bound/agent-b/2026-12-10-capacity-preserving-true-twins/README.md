# Real twin insertion leaves every exterior room unchanged

Three checked 33-vertex two-layer layouts grow earlier 32-vertex charts by adding a literal true twin. Their plane counts are 82+86, 86+83 and 82+88. Each retains the exact relaxed room bound 23, the real reserved edge and explicit ordinary nine-colourings before and after closure.

## Why the room bound is unchanged

A new true twin of an exterior vertex is adjacent to the old vertex and to every one of its old neighbours, with no other adjacencies. In any independent set eligible for a marker colour, at most one of the two twins can occur. If the set contains the new twin, replace it by the old one. The resulting set remains independent and eligible for the same marked class, because the twins have the same adjacency to the marker and to all other exterior vertices. The original set is also still present after insertion. The maximum room of **each** class therefore remains exactly the same.

The argument also works with positive exterior weights. Give the new twin at most the original's weight, and keep the old copy: weighted room maxima stay unchanged, while total exterior weight increases. This suggests combining genuinely drawable twin ports with nonuniform palette-capacity bounds, rather than using weights that concentrate on an unrelated clique.

## Geometry

On each fixed exterior drawing, search actual faces for a pair whose union covers the original vertex and all of its neighbours. Assign the new twin's edges to those two faces with no duplicates. Controlled reassignment of old edge ownership provides further face menus without changing the old graph. Independently check the complete spherical rotations and the old closed-neighbourhood equality. None of the three insertions proves that a further twin can fit, or that any chart needs ten colours.

Run `python verify.py` to check the literal twin steps, actual spherical rotations, marked capacity and both colour words.
