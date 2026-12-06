# Three-centre rooted tree seams on actual planar pages

The earlier [two-centre seam](../2026-12-06-dual-disk-seams/README.md)
is a special case of a rooted forest cut. In each
page, erase the interior edges of one selected patch
with a simple disk boundary. To the old boundary
attach an ordered forest on three new vertices, each
tree with exactly one old boundary anchor. Cut the
disk along the forest by taking a contour walk.
Every newly exposed occurrence is then a vertex on
the boundary of the cut polygon. Additional spokes,
centre edges and old chords can be chosen simultaneously
provided the chosen chords do not interleave in the
same polygon and do not duplicate another edge.
Gluing back the forest gives a literal planar drawing
on each page.

The six tested modes distribute the centre forest
edges between the two pages in different ways:
a path on one page and three pendant centres on the
other, a path and a single edge on opposite pages,
or separate centre edges with an isolated centre on
each page. Both anchor choices and the actual rooted
tree and ordering are recorded, and neither page
is inferred from a graph's chromatic number.

The 18 archived exact scopes use all six modes
for each of three labelled starting controls. The
resulting orders are 24, 36 and 41. The replay checks
2,670 optional placements, 11,056 literal proper
nine-colourings and 85,078 branch nodes. For each
archived scope these palettes cover every admissible
choice, not merely the sampled final graphs. Other
old disks, anchor choices and centre forests are
not excluded by this checkpoint.

Run `python3 verify.py proof-*.json.gz` for the
standard-library replay of the old sphere maps, disk
boundaries, rooted contours and palette certificates.
