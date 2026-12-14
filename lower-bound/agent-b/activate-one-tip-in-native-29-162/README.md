# An actual Hall cut in the overlapping-reader drawing

A second native 29/162 drawing of the K6-minus-one-edge reader interior
keeps the same literal 23/118 old graph, has five old neighbours per
reader, and has two complete 81-edge planar layers. This is a new set
of old contacts, chosen by a constraint on the colour projection rather
than by another random trial. It differs from the earlier native
geometric calibration, in which neither tip's cut could ever fire.

A proper old nine-colouring witnesses a genuinely collective failure
on the common four readers and tip 28: each of those five readers sees
exactly the hues 0, 1, 2, 3, 4. Hence they have the identical four-hue
list. Every proper subset of those five readers extends that fixed
old word, but the full five-clique cannot. The other tip, 27, does not
eliminate that word and in fact cannot ever trigger its own five-way
cut. Its old contact projection contains the literal checked K7 when
each contact set is completed for the purpose of the projection.
That projection is not an edge set on either planar layer.

The full 29/162 graph still has a proper nine-colouring and contains
the verified nine-chromatic old half. The 227 saved exploratory
old words did not show this activation; the projection first and
exact ordinary-nine reconstruction recovered it. The next constructive
lever is to co-design the second tip's old contacts, or remodel some
old edges while preserving rank nine, rather than intensifying naive
random sampling or claiming a completed ten-colour graph.

Run `python -S replay.py`. It checks both labelled planar layers,
the proper nine-colouring of the full graph, non-eight-colourability
of the old half, the exact fixed-word failure of tip 28, and the
projection clique that blocks tip 27.
