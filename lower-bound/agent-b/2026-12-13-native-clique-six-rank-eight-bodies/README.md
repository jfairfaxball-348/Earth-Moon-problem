# Native sparse rank-eight donor bodies with clique number six

I trimmed actual planar layers of the checked 38/193, clique-six biplanar nine-critical graph, using bounded ordinary colouring to keep the rank above seven. The edge deletions and then removal of unused vertices preserve an explicit pair of layers. After deduplication by unlabelled graph isomorphism, the sample contains five distinct underlying bodies: one **22/91**, two **23/93**, and two **26/105**.

For each body we give the same labelled edge sets, two spherical rotations, a literal six-clique, a proper eight-colouring, and an independently replayed DRAT proof of non-seven-colourability. The standard-library front end also separately excludes every seven-clique. The bodies are exact-eight. These are genuine low-clique replacements for the (K_7)-rich cone sources, not ten-colour witnesses.

None of the five can simply be joined to two true universal apices. With (n) old vertices and (m) old edges, even without an edge between the two new vertices the added (2n) spokes leave the whole graph Euler-compatible only if (mle4n). These examples have (4n+1) or (4n+3) edges. Retain them as starting bodies for distributed palette restrictions or a genuinely new sparse representation, not a demand to complete all full-cover spokes.

[Exterior separation test](EXTERIOR.md) gives a second, independent geometry screen for related twin-apex designs and a reproducible sharp small positive control. A full exterior (K_7) around two noncofacial twin apices cannot be repaired by more owner trials. One needs genuine overlap or a nonliteral lower-clique exterior.

## Replay

Run `python -S replay.py /path/to/drat-trim` (or omit the path if it is on PATH). The verifier derives the formulas on the same labelled old bodies and pins the clique colours only by colour-name symmetry. The proof encoding uses gzip and base64 for portability; no Python package is required. `python -S replay_exterior.py` separately runs the exterior's pure-standard-library check.
