# A five-clique controls the marker matching budget

This builds on the [paired-marker exterior bays](../2026-12-10-paired-marker-three-bays/). The new, independently replayed graph has **34 vertices, 181 edges and a relaxed exterior room bound of 23**. It still admits nine colours. It is not a ten-colour witness.

## The compensating profile

Let the marked induced graph (M) have seventeen vertices and independence number at most two. Every proper nine-colouring has one marker singleton and eight marker pairs. Let (Y) be an actual clique of marker vertices and (Xsubseteq M-Y). In this profile:

- Every active pair meeting (Y) has room for at most two outside vertices.
- A marker class wholly in (X) may have room for four.
- Every other marker class has room for at most three outside vertices.

A clique vertex of (Y) can never share a marker pair with another vertex of (Y). Therefore, when the singleton is in (Y), at least (|Y|-1) pairs pay the one-slot reduction. Otherwise all (|Y|) do. Against those reductions, count the extra slot for each selected class wholly in (X). The matching dynamic program imposes both conditions on the **same actual marker matching**; it does not add the largest possible number of large rooms to the smallest possible number of reductions taken from an unrelated matching.

For the saved five-clique (Y={0,2,7,8,15}) and (X={1,4,6,10,11,13,14}), the exact profile bound is 23, and the actual graph attains 23 in this relaxation. Thus **24 exterior vertices with this profile** would exclude every ordinary nine-colouring. Unlike the room-27 route, this does not require building a 28-vertex exterior of independence number three.

The profile permits genuine four-vertex rooms, but the charts in this packet do not need that permission: their largest single room is still three. The benefit already realised is that the mating-clique budget is preserved under new native growth.

## Native stages

The actual 30/153 one-bay predecessor grows through 31/163, 32/168 and 33/174 to **34/181** (91 and 90 plane edges). All stages keep the same marked induced graph and literal closing edge; each has a proper nine-colouring before closure with the endpoints equal, and an ordinary proper nine-colouring after closure. This is growth at unchanged capacity, not evidence that the remaining growth is easy.

On the 34/181 chart there are 13,984 marker matchings; their relaxed capacities are 22 in 8,548 cases and 23 in 5,436 cases. All extended in the exact scoped colour check. In particular, a shared-marker sum of such unrestricted modules cannot create a contradiction just by repeating those marker relations.

A possible further improvement is to put a genuine nine-chromatic subgraph entirely in (M-Y). Then every nine-colouring uses all nine colours on (M-Y); the unique marker singleton cannot lie in (Y). This would make *all* clique members pay a reduction in every matching. No such additional native marker is claimed here.

Run `python verify.py` for the standard-library replay of both spherical rotations, the colour words, the actual tag rooms, and both the real and profile matching maxima.
