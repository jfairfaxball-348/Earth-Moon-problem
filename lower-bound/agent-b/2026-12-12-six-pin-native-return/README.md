# Six actual colour pins and a conditional two-site return

This develops a different variant of [Agent A's five-pin repair and three-choice gate](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/9ed55ec1dd61089685efa87c6469a73711c89d97), starting with the split receiver from [the open B relay](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1018). Two native **13/65** graphs have 32 and 33 edges on their respective planar layers.

The old body is K5 joined to C5, with clique labels 0 through 4 and rim 5 through 9. An actual b is universal on that body. Two actual terminals a,x see b and collectively cover the body. Consequently a and x cannot have the same hue in nine colours: that hue and b's would both be absent from a body that needs eight colours. The three actual clique sites 0,1,2 now see both terminals. Thus **a,b,x,0,1,2 carry six distinct hues in every nine-colouring**, despite no edge a–x.

The terminals' available body sites are different. Their exclusive clique return slots are 3 for a and 4 for x. On the rim one can use only the adjacent pair 7,8, while the other can use only 5,6,9. If neither clique return is used, both terminal hues occur on the rim. The short side can occur only once. The long side must repeat: otherwise three pentagon sites would have to share the last rim hue. Its only possible repeated pair is the actual nonadjacent sites 6,9.

Each split gives the complete five-mode relation for (a=3, x=4, long hue appears on both 6 and 9). The all-zero mode is impossible. Simply adding edge 6–9 would produce a triangle on the old rim and hence a literal K9 with the five old clique labels and b; the repeated-hue branch needs an alternate shared geometry, not direct rim closure. This is a native conditional colour relay with six pinned hues, not itself a ten-colour graph.

The standard-library verifier pins the actual old K6 palette and exhausts all rim and terminal words. It independently checks both labelled planar rotations, exact nine, the complete projected relation and the forced distinct pins.

## A compiled exact-ten branch cover, not yet drawn

The finite table above has 84 ordinary nine-words after pinning the old actual K6 labels. For each such word, at least one old body site (u) carries (a)'s hue and one (v) carries (x)'s hue. Eight pairs ((u,v)) suffice to cover all the words (and seven do not suffice for this exact table).

For each selected pair, attach a private real K7. Each of its seven sites sees (b), exactly one of the actual sites (a,u), and exactly one of (x,v). Balance each two-site support 3+4. In the covered old word this K7 has only six hues available; a ninth colour is impossible. Ten colours suffice because on a ten-word each new site excludes at most three hues, and the private cliques can be coloured independently. The resulting labelled **69/401 exact-ten** target is K9-free by the balanced contacts and is one edge below the whole two-page Euler ceiling. **Its planar split has not been certified.** This compilation only makes the remaining geometric task precise. It does not presume that a private clause, let alone all eight simultaneously, fits the two pages.

Run python -S cover_candidate.py to replay the finite cover and the labelled target. The exact target data are in candidate-69-401.json.

A further aperture constraint: an extension keeping the 13/65 chart induced and unchanged in which every new vertex has at least four old neighbours is always nine-colourable if it is biplanar. For any nonempty remaining set of (s) new vertices, let (g) count its old contacts and (e) its internal edges. Euler gives (e+gle 6s+1). If all these vertices have degree at least nine with the old chart kept, (9sle2e+gle12s+2-gle8s+2), so (sle2); but (ele1) now gives (2e+gle6s+2<9s). Peel the new sites greedily against an arbitrary old nine-colouring. The private K7 clauses use three old contacts per site, and therefore are not of the excluded high-contact type.
