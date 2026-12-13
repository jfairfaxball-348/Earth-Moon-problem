# Native 12/45 NANDs with two physical separator pins

Four actual terminals 0,1,2,3 carry the equality flags 0=1 and 2=3. In ordinary nine-colourings the modes 00, 01 and 10 all occur, while 11 is impossible. Six drawings are recorded. Every one uses precisely 45 edges and has two actual pins whose deletion disconnects **both** marked pairs on **both** sheets (without deleting the other pair). This is a colour-constraint gadget, not a ten-colour graph.

The stronger separator is geometrical as well as numerical. It lets an exterior mount connect the two pairs through real shared sites rather than supply a forbidden direct path. In particular it avoids the earlier 20/102 OR plus 14/61 NAND's forced seven-site overlap and insufficient duplicated-edge budget. It does not assert that this complementary XOR is already drawable.

## The colour certificate

When both pairs match, merge their two actual pairs of labels. The result is the literal K₁₀. Every edge of K₁₀ is represented by **exactly one** actual edge in the twelve-site graph. Hence a nine-word cannot have both matches. Conversely removing any one actual edge gives a proper nine-word with both matches: in the quotient K₁₀ minus one edge, its two gap ends take the same colour and all the others take different colours; lift back to the actual graph. Thus every real edge is essential for this exact NAND relation. The three accepted nine-words are explicit.

## Construction

An initial bipartite-phase terminal used a new real triangle. The two equalities would make its three sites see the same seven distinct hues and leave only two available. Removing an unused guard and identifying the two equal pairs gives K₁₀. In the actual native drawing, retain just one representative edge for each edge of that quotient. Choose the representatives so that deleting two marked real pins disconnects the pair endpoints in both sheets. The rotations certify what remains; the quotient is for colour only, not a claimed planar graph.

Run python -S verify.py. It checks both disjoint spherical layers, the exact quotient, both actual separator pins, the three permitted words, and the lifted nine-word for each of the 45 edge deletions.
