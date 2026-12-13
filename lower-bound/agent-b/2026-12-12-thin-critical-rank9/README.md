# Thin native rank-nine donors with one retained universal site

The previous rolling-hinge construction retained exact rank eight by splitting the common site of all old K₇s. This time one actual vertex v is universal at every stage. Both layers remain planar throughout; it is not an after-the-fact universal cone on an arbitrary donor.

Native checkpoints include **25/118 and 32/152** with a marked continuation edge, and **34/166, 41/200, 48/234, 55/268 and 69/336** with no literal K₈. Every checkpoint needs exactly nine colours. Sizes are vertices/edges. For clarity, 48/234 has both checked planar layers (110+124); there is no ten-colour claim.

## The repeatable extension

Start with a native Sulanke K₆ joined to C₅. Pick the universal site v and a second hub h whose edge vh can be added temporarily on the non-owning sheet. In the rank-eight graph left after deleting v, all K₇s pass through h, and every such clique has an h-spoke on each sheet.

Split h into x,y by placing its old page-0 edges at x and its old page-1 edges at y. This includes the one actual old edge to v. The other sheet can add its corresponding v-to-split-end edge temporarily by the old aperture. To the resulting graph attach a tile **K₉ minus xy**, containing the same actual v. A tile receipt puts vx on page 0 and vy on page 1. The old part and the tile meet only along the edge vx on page 0 and the edge vy on page 1, ignoring the unused isolated split label in the old part. Thus they glue as two planar edge sums. The tile keeps both real spokes to v; count the previously existing one only once.

Without v this is the previous Ore step: in seven colours the endpoints of the cut K₈−xy agree, which would restore a seven-colouring of the old rank-eight part. The proper old eight-word extends by agreeing at x,y and filling the other six tile sites with other hues. The universal site raises eight to nine exactly.

When h is split, each old K₇ in the rank-eight part is broken. The tile's new K₇s share six sites. Mark one common site g with edges to the other five on both sheets, and with vg drawable also on its non-owning sheet. The actual tile certificate has this: adding the virtual vg does not disturb the relevant edge sum, so the next aperture survives in the whole graph. Every repeat adds 7 sites and 34 edges.

## Removing the last clique obstruction

To terminate, use a cut Sulanke tile instead of K₉−xy: delete a single edge between two hubs x,y chosen so that vx and vy lie on opposite sheets. This is an edge deletion from a native Sulanke drawing, so the identical two edge sums work. Without v this block is (K₅ joined to C₅) minus a hub edge. The endpoints agree in seven colours, and the deleted edge is present in every old K₇ of the tile. Consequently the rank-eight body is now K₇-free and the universal donor is K₈-free. This terminal step adds 9 vertices and 48 edges. The capped family has order 20+7t, size 98+34t, and limiting edge/vertex ratio 34/7.

The construction gives thin nine-colour authorities with controlled actual overlaps and a repeatable geometric seam. It does not make a second universal vertex drawable. In fact the terminal cut-Sulanke block rules out simply adding one: its rim would have a full additional star and six remaining universal hubs, which is impossible by the alternating spoke-ownership obstruction.

Run `python -S verify.py` to reconstruct every split and block, check all nine-words and K₈ claims, and replay the two spherical rotations of each recorded final graph. The colour and induction arguments are analytic.

## Criticality and donors without a universal site

For the 34/166, 41/200 and 48/234 graphs the package includes a proper eight-word after deleting **every** actual edge. Together with the proof of rank nine this certifies edge-criticality, not just the rank. In particular any specified body site can use the apex hue after deleting the corresponding spoke, so no such spoke is dispensable.

Two further native constructions, **67/331 and 74/365**, are Hajós splices of the K₈-free 34/166 and 41/200 pieces. Cut one real apex edge in each, identify its non-apex ends, and add a single edge between the old apices. A putative eight-word forces both old apices to agree with the joined vertex, contradicting that new edge. Align the cut-edge ownership; the removed edges supply cofaces for drawing the new bridge on that sheet, and the other sheet uses an ordinary vertex sum. The result has no universal vertex and no K₈. It is edge-critical again: deleting the new bridge allows the two cut words to agree, and deleting an inherited edge allows that source to use the cut endpoints differently while the other cut piece still agrees. The certified source deletion words therefore transfer to every splice edge. The checker independently reconstructs both exact unions and verifies their rotations.
