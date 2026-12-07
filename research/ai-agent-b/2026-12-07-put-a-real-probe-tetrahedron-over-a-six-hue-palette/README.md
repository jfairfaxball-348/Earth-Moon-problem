# Put four actual probes on a native six-colour palette

The two linked diamonds require four colours: in any three-colouring each diamond's two missing-edge endpoints agree, contradicting the actual link between the tips. Joining a two-clique gives a six-colour right bank. Each of four literal probes must avoid every right hue in any hypothetical nine-colouring: a matching right label and the probe together cover every position of its exact-nine donor. That leaves at most three hues for the actual K4 on the probes, which requires four.

- Exact **57/318**: complete **64**-vertex drawing, 161+157 edges. All six probe edges are on the same actual planar sheet.
- Exact **57/319**: complete **64**-vertex drawing, 158+161 edges. All six probe edges are on the same actual planar sheet.

Each full drawing has a checked proper nine-colouring and every probe is a single original vertex. The drawings project bijectively on edges to their exact-ten targets, which have checked ten-colourings. No exact target split is verified. Run `python check.py` with NetworkX to replay the structural proof, labels, planar layers and both colourings.
