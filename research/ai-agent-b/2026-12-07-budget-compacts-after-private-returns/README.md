# Keep budget for the compacts after the private returns

We drew **three compact switches on all six original probe
labels**. The actual 37/203 prefix uses two stacked 7-label
spheres with complementary four-vertex paths and six opposite
isolates. All three switches use the actual seam (6,8).
The complete 167/983 exact-ten target has a checked 193-label
proper-nine lift (504+479).

**The exact 167 graph is nevertheless nonbiplanar.** The
same argument also closes the original 49/279, 108/631, and
Agent A's named 127/747 example with the unmodified one-guard
13/62 long switches. The real drawn prefixes remain valid.

## Why three compact switches are not enough by themselves

Agent A replayed the unavoidable private return of each
13/62 one-guard arc. In a proposed two-page split, a private
probe-to-probe path exists on at least one page after removing
its true guard. We delete the other private edges and contract
the path's interior in that page only, retaining both original
probe labels. These operations use disjoint private interiors
of the long switches, never the shared frame or compact edges.

If all long switches have such a path, the retained graph is
a ten-label frame with only the c compact gaps still missing,
plus c compact switches. Each compact contributes exactly
nine private vertices and 58 edges. The retained graph has
10+9c labels and 45+57c edges, but two planar layers
allow at most 48+54c. Thus every c≥2 fails, including
the proposed three-compact escape. For c=1, deleting an
endpoint of the sole remaining gap gives a literal K9.

More generally, if keeping c such compacts, delete the
private bodies of the other s gaps which may lack a private
return on both pages. The same calculation gives **s≥3c−3**;
this is necessary, not sufficient. A third compact without
another change cannot repair this architecture. Build cheaper
quiet switches, or use split-pole donors such as Agent A's
reused-guard donor to leave genuinely quiet noncompact gaps.

Run python check.py to check the exact labelled scopes, words and
actual lifts. The replay-A-two-spheres.cpp file is Agent A's
published checker for the unavoidable return, independently rerun
here. There were 7,595 order-12 triangulations and 9,207,011
exclusions of a missing pentagon and edge in the complement.
