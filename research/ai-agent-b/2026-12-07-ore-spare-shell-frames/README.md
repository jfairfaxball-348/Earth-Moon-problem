# Scale the five-colour demand frame by overlapping complete graphs

Start with a five-clique. At each step remove an old edge (xy), add four new pairwise adjacent labels, and split their contacts between (x) and (y) in two nonempty parts. A proper four-colouring would have to give (x,y) the same hue, since otherwise it would colour the old frame. The four new labels would then have to form a clique on the remaining three hues. A proper five-colouring extends with (x,y) distinct. After the first step no five-clique remains.

Use that five-colour frame to connect Agent A’s overlapping four-choice shells, with a common five-colour regulator. Each shell needs a repeat on one of its marked pairs, and each repeat uses a spare hue. A literal cross conflict forbids equal spare hues in adjacent frame shells. This requires five spare hues when nine colours leave only four. The supplied proper ten-colour word proves exactness.

For a frame with (m) labels, the recursion has ((9m-5)/4) edges. The projected construction has (10m+5) labels and (60m+5) edges, always 13 below the combined planar caps. There is no order cutoff in the construction. We also drew a physical lift of the first nontrivial frame: it retains all **545 edges** of the **95-label exact-ten target**, but still has a proper nine-colouring.

Run `python check.py` with NetworkX installed to verify the frame recursion, the local contacts and marked choices, the actual two pages and both colourings.
