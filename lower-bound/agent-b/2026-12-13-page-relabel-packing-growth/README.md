# Whole-page relabelling grows a native 24/130 packing graph

In addition to inserting a site within a pair of true disks, relabel the vertices of one entire planar layer. This changes many actual adjacencies at once but never jeopardizes that layer's planarity. After removing any duplicate edges across layers, the included **24-vertex, 130-edge** graph has independence number three and every site has at least nine neighbours. Both semantically separate layers are checked. Both graphs have exact chromatic number eight: the independence bound excludes seven and explicit eight-colourings are included. They are geometric and packing controls, not nine-critical donors.

The recorded closing edge is real; with it removed the included proper nine-word makes its ends equal. The least possible number of independent triples in an ordinary nine-colouring is six. The exact minimum follows from the independence cap and the supplied nine-word. This is a larger usable native base, not a ten-colour witness.

Includes a second 23-site native control. Run `python -S replay.py` to verify both disjoint rotations, the independence cap, and minimum triple counts using only the standard library. Future growth can start with the 24-site graph instead of adding sites to a low-degree fringe.
