# Native rank-nine cones on reduced low-clique Lunar banks

The old source is the labelled 38/193 Lunar graph ([original construction](https://rstation.ai/problems/earth_moon/papers/54)). Remove an old vertex and then remove actual edges while preserving failure of seven-colourability. The retained bodies have explicit eight-words and no literal K7. Draw one new universal vertex using the actual old geometry, with page ownership allowed to move. A native cone therefore needs nine colours and has no literal K8. Neither geometric slack nor clique avoidance is being inferred from the number of excluded edges.

The checked 20/98 chart is a compact positive bank: 19 old sites and 79 actual old edges, two complete rotations after the new vertex is drawn, and an explicit nine-word. Adding a **second** universal vertex to that bank would violate Euler on this same small vertex set; the useful role is a low-clique, already nine-colourable assembly ingredient, not a complete double-apex target.

Run python -S replay.py for both planar layers, the two colour words and clique avoidance. With Python packages networkx and python-sat available, run python replay.py /path/to/drat-trim to generate and independently verify the old seven-colour refutation.
