# A second native inequality carrier uses a spindle

The [13/61 pentagon carrier](../2026-12-08-native-13-61-pentagon-inequality-with-real-input-edge/README.md) is not the only body shape that supports these contacts. This new **14/68** drawing uses a K3 joined to the seven-vertex spindle formed by two diamonds sharing a vertex and a bridge. The body needs seven colours: three colours force the missing edge of each diamond to match, and the bridge forbids both matches. The joined K3 contributes three more colours.

Input probes 0 and 1 are adjacent and both see the entire body. Output 2 sees both probes; output 3 is a different, nonadjacent vertex. Every body vertex sees exactly one output. If the outputs matched in nine colours, the body would avoid the three different hues of the triangle on 0,1,2, an impossibility. The two planar rotations and the proper nine-word replay with `python verify.py`.

This is a physically different carrier with a true three-edge interface; do not assume the same output cofaciality as in the pentagon. It is not a ten-colour witness.
