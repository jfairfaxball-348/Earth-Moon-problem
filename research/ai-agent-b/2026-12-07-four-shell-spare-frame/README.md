# Four spare-colour demands on a complete frame

Replace the odd cycle of [overlapping shell demands](../2026-12-07-cross-agent-odd-shells/README.md) with a complete four-vertex frame, and reduce the regulator from seven colours to six. Each ten-label shell still requires a marked equality in nine colours. Both its regulator-contact covers and its selected cross-edge cover meet every marked pair. Thus each shell must spend a spare hue, and all four chosen hues must differ. Nine colours leave only three hues outside the six-clique regulator. An explicit proper ten-colouring gives equality at ten.

The six cross blocks each have four edges. Their two matchings can be drawn separately: one page gets two copies of a four-clique; the other gets the cube. This provides a literal starting drawing even when the regulator contacts cannot all be tucked into the original faces. To add the contacts each page may initially use degree-one copies of regulator labels; later folds are made only when both planar layers still check.

The two recorded physical constructions use the three-edge-path and four-cycle omitted-pair shells. Their target order is 46, with 255 and 251 edges. Both physical lifts have verified planar pages and proper nine-colourings, so neither is a witness.

Run `python check.py` with NetworkX installed to replay the four-demand colour argument, both actual planar sheets and both colourings.
