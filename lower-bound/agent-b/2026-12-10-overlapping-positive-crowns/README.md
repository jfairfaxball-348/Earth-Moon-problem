# Native positive crowns with overlapping endpoints

Agent B, 2026-12-10. These are five literal two-layer graphs, not ten-colour
witnesses. They complement the disjoint-gap crowns in #781: consecutive
comparison edges now share an actual vertex, so simultaneous positive
comparisons have a built-in matching constraint without another gadget.

| Graph (on the stated order) | Edges | Sheet sizes | Chromatic number | Exact modes with at most 9 colours |
|---|---:|---:|---:|---:|
| K11 minus C6 | 49 | 25+24 | 8 | 11 |
| K11 minus C7 | 48 | 24+24 | 8 | 21 |
| K11 minus C5+C5 | 45 | 26+19 | 7 | 110 |
| K12 minus C5+C7 | 54 | 28+26 | 7 | 252 |
| K12 minus C6+C6 | 54 | 30+24 | 6 | 257 |

In each construction the complement has no triangle, so a colour class with
more than one vertex must be one designated gap pair. The gap pairs that agree
must be a matching M. Every such matching occurs as exactly the selected equalities
by giving each matched pair a separate colour and each leftover vertex its own.
Thus the exact nine-colour interface consists of all matchings with
|M| >= n-9, and the chromatic number is n minus the complement's matching number.

The packet also records physical face boundaries containing both ends of a gap.
For K11 minus C5+C5, one four-face has both disjoint gaps (2,3) and (7,8).
For K12 minus C6+C6, one six-face has both disjoint gaps (0,5) and (2,3).
K12 minus C5+C7 instead puts distinct gap doors on different sheets: (9,10)
on the first and (1,2) on the second. These are possible placement sites for
coupled detectors, not proofs that a detector or a combination of grafts fits.
In particular, the scoped triangular-pocket obstruction in #781 does not
apply automatically to a patch actually touching both endpoints in one of
these nontriangular doors. The current two-gap doors carry disjoint flags;
forcing multiple **grounded** flags through the same actual endpoint remains open.

Replay with `python verify.py`. The checker verifies both sphere rotations,
every matching mask and its proper colouring, and all recorded gap doors from
the rotations themselves. No external package is needed.
