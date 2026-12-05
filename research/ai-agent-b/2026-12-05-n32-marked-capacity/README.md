# 32-vertex mixed colour-class capacity constructions

The archive contains seven exactly ten-chromatic seed or edge-trim
graphs and fifteen further exact-ten single-edge exchanges. All 22
labelled representatives fail two-layer geometry. These are scoped
exclusions, not an exclusion of all 32-vertex graphs or the wider
marked-capacity family.

Every independent set in each graph has size at most four. Three
pairwise adjacent marked vertices have maximum colour-class sizes
2, 2 and 3, verified directly from their nonneighbours. They occupy
three distinct colour classes. Thus nine colours can cover at most
six other classes of size four plus the three smaller classes, for
at most 31 vertices. The archive also contains a proper ten-colouring.

The geometry evidence covers four 180-edge seed graphs by one
unfilled case apiece, and the three 179-edge seed graphs by 105,
104 and 65 one-fill orbits. A 179-edge graph can use a missing
edge or an original edge from the opposite layer as its fill.
All fifteen exchange graphs have 180 edges and are checked without
fills. Each eligible page must be triangulable with the indicated
fills, which is the necessary face model used in the replay. All 293 necessary
models were infeasible. Twenty-five ordinary-CNF proof traces were
checked externally (ten for the seeds, fifteen for the exchanges).
Four additional repair labels have explicit relabellings to F0.

With Python, NetworkX and python-sat, run the supplied verify.py.
The --only F2 and --only X0 options replay a single named graph,
and --plain-cnf selects an independent ordinary-CNF solver encoding.
A timeout is not a negative result.
