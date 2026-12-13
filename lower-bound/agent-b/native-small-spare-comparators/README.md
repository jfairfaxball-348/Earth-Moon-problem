# Native two-site spare comparators on an actual K8

In any proper nine-colouring of a graph containing a labelled K8, exactly one of the nine names is absent from the clique. Call it its spare name. Three small, fully native bodies (13/66, 14/72, 15/77) each have an adjacent marked pair on which **exactly one site uses the spare name**. Both choices occur. The shapes were found by thinning the old [weighted native controls](../native-weight-support-compression/README.md) while preserving rejection of spare omission at both marks. They are not claimed to be new as unlabelled rank-nine graphs.

The portable checker fixes the clique colours, then directly enumerates the tiny outside palette problem. It verifies all rotation systems, the non-omission claim, both alternatives and an ordinary proper nine-word. An eight-word would omit the ninth name on both marks and is impossible. Run `python replay.py` with the standard library.

## What would amplify this into a witness

If several such comparators can be built on the same physical K8 while sharing actual mark labels, each true comparator edge alternates a binary label: spare or not spare. Therefore an odd cycle of those comparator edges excludes nine colours. A weaker spare-pair guard only needs at least one endpoint to be spare, provided that the edge between the two marks is genuinely drawn in the final graph.

This is a sufficient chromatic recipe, not a claimed native co-gluing. Co-gluing two nearly saturated bodies on just the eight labels is obstructed by density: if their individual deficits from the bound 6n−12 are d1 and d2, and they share t labels and e same underlying edges, the union needs e≥6t−12−d1−d2 before any new contacts. For t=8 and e=28 this needs at least eight edges of combined deficit. Our compact witnesses have deficits 0, 0 and 1. Further actual common labels, looser guard bodies or genuinely different palettes are necessary. Avoid repeating literal K8-only merges.
