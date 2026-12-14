# Native held-edge receiver: two probe hues must differ

This is a literal **19-vertex, 89-edge** graph with 44+45 planar layers
and exactly nine colours. It grew from a native 19/88 split receiver by
restoring the actual edge 0–5 on sheet 1. Labels 17 and 18 are the
output probes and are **not adjacent**. Their combined neighbourhoods
cover every old label. The old 17-vertex graph with 0–5 held needs nine
colours, so if the probes shared a hue, the old graph would have only
eight hues available. Hence the held input enforces a genuine output
inequality, not a virtual edge, in every ordinary nine-colouring.

The graph before restoring 0–5 has an exact three-state port relation
on (0,5) and (17,18): both pairs may match, just the input pair may
match, or both pairs may differ. Input-different/output-equal is
impossible for the same eight-hue reason: an input-different word
would still properly colour the old graph with 0–5 restored. A proper
word for each allowed state is included.

This positive native module avoids a universal physical apex by using
two complementary probe contact sets. The distinction matters: the
literal old graph with 0–5 restored has an eight-clique. Identifying
the output probes would create a K9, so that quotient is ruled out,
not a near witness. The useful next step is to transfer the real
held-edge construction to old nine-chromatic bodies without an
eight-clique, or combine through a genuine shared separator, not by
folding these literal probes.

Run `python -S replay.py` for both rotations, the exact rank, the
complete four-port relation and the literal K9 quotient obstruction.
