# Two helper palettes guard a third nine-colour donor

Take three copies of the eleven-vertex six-clique joined to a five-cycle. Each needs all nine colours in any proper nine-colouring. The first two are helpers: a shared centre sees nine vertices in each, missing a named pair of guards on each helper. The centre's colour must therefore be one of those two guard colours on **both** helpers.

Now a vertex of the third donor can be kept off the centre's colour by joining it to **both guards of either helper**. It need not meet the same helper as its neighbours. If every vertex of the third donor is thus guarded, that donor still needs all nine colours but can't use the centre's colour. This proves the lower bound of ten for the labelled **34-vertex, 190-edge** abstract target. Its explicit ten-colouring and the absence of a nine-clique are checked separately.

The two helpers already have a physical drawing when they share their centre. The supplied two-page scaffold also routes both guard contacts to **four** receiver vertices. It has a verified proper nine-colouring. No planar split is asserted after the other receiver contacts are added. The remaining geometry is a choice of two routes per receiver, from either helper, not a demand for a universal new vertex.

    python -m pip install networkx
    python check.py
