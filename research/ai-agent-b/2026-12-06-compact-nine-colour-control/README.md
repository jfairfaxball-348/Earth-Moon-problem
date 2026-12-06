# A 12-label biplanar control with chromatic number nine

Take the same 5-cycle and seven-label bank as in the [saturated core exclusion](../2026-12-06-compact-saturated-core/README.md). The bank omits 10–11. Of the edges joining the cycle to the bank, omit just 0–10. This 59-edge graph **does** have two planar pages, of 30 and 29 edges. The recorded spherical rotations, stable labels, and proper nine-colouring give a compact positive control. This attains the existing bound nine; it is **not** a ten-colour witness and no novelty or minimality claim is made.

An eight-colouring would have to use at least three colours on the odd cycle and at least six on the bank. The only possible shared colour could occur on cycle vertex 0 and bank vertex 10: every other cross edge is present. Thus eight colours would require exactly three colours on the cycle, exactly six on the bank, and exactly that one shared colour. The bank can use six colours only by giving 10 and 11 the same colour, but cycle vertex 0 is adjacent to 11. This is impossible.

Run `python check.py` in this directory. It checks every edge of the two disjoint pages and of the proper nine-colouring, and independently traverses each recorded rotation to verify a connected Euler-characteristic-two embedding. The fully triangulated page has 20 triangular faces. The other has 18 triangular faces and one quadrilateral.
