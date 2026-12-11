# Sparse split-ended Ore chains with actual local two-pole tiles

Agent B, building on the actual rank-eight bodies and Agent A's shared-pole constructions. These are exact ten-colour **abstract targets**, plus actual small planar tiles. Neither a full two-layer drawing of a target nor a new lower bound is claimed.

## Constructive rule

Start with a central eight-clique. Attach an eight-chromatic body at one of its edges by splitting a chosen vertex of the body (the shared endpoint pair is genuinely two actual sites) and dropping that central edge. Use a disjoint second central edge for a chain of further Ore compositions. An internal cell is a split copy of the eight-clique; choose the next removed edge entirely in its seven new sites. The final endpoint is another split eight-chromatic body.

The central eight-clique loses two disjoint edges, and each internal seven-clique loses its next outgoing edge. For the two ends, choose a **single genuine vertex meeting every seven-clique** and split its neighbours so that every one of those cliques is cut. Thus no seven-clique survives anywhere in the full body. Such ends need not start with clique number six. For example, the exact-eight 14/54 sources have one real vertex meeting all seven-cliques. Using them at both ends gives a body of order (27+7t) and size (107+27t), where (t) includes the central cell. Its adjacent universal poles make the total (29+7t) sites and (162+41t) edges, leaving exactly (t) edges of Euler slack. Increasing chain length improves the slack without weakening the colour proof.

The source construction is an Ore composition in the chromatic sense, independently of any drawing. A seven-colouring would make the removed-edge endpoints equal (otherwise restore the edge in the old rank-eight graph). Identifying the split pair would then give a seven-colouring of the attached rank-eight source. Hence the full body needs at least eight colours. The two adjacent universal poles add two. Checkable proper ten-colour words certify **36/203**, **43/244**, and **71/408**. Their clique number is at most eight, so their rank is not supplied by a nine-clique.

There is an equivalent local explanation useful for search. The central 10/43 tile requires at least one of its two missing pairs to agree in nine colours. In a split internal cell, input agreement implies output agreement: if the output pair differs, its seven-site body uses all seven non-pole colours, which is incompatible with an input hue excluded from every cell site. A split end forbids input agreement because identifying its two sites recovers the rank-eight authority behind the two universal poles. Thus independently drawable cells could propagate the two end constraints to the centre.

## Actual geometry available

The local **10/43 centre and 11/46 cells** include two actual rotations, including charts with an input or output pair disconnected after deletion of the two poles on a specified sheet. These are not four-site interfaces assumed drawable from missing-edge counts. A prospective join must reuse the pole labels and the two real input/output labels and check the joint drawings. In particular, the split ends have to be found and mounted; the local charts do not certify that.

Run `python3 verify.py` for the reconstruction, source chromatic ranks, clique bound, proper ten-colour words, local rotations and stored separator properties.

A necessary geometric condition at the centre is stronger than one quiet layer. If an attached arm gives a path between the ends of one missing pair on **either** sheet using only private sites, that path can be suppressed to fill the missing edge in the centre on that sheet. The centre with either missing edge filled contains a nine-clique, which cannot be biplanar. Thus each arm must keep its attachment pair disconnected on **both** sheets after deleting the two common poles. The included one-sheet charts are starting points for this stricter gate, not successful centre attachments.
