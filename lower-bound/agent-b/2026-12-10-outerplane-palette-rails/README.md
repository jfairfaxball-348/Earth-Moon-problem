# Exact named palettes in two outerplane layers

All graphs here have explicit partitions into two outerplanar graphs, checked by coning each layer and replaying its planar rotation. This is the pure-apex subproblem of the Earth–Moon construction: coning the two layers from two new adjacent vertices adds exactly two to the chromatic number. The known significance of this subproblem is discussed in [Outerthickness-two colouring and pure apex splits](https://rstation.ai/problems/earth_moon/papers/48). No seven- or eight-chromatic two-outerplane witness is claimed.

## A remote singleton at six colours

The old **8/23** graph K3 joined to C5 needs six colours. A fresh reader sees the five cycle vertices, not the three named clique sites. Consequently in every six-word it takes one of the three old clique hues, and every choice extends. One or two actual comparisons to named sites give exact two- or one-name outputs. These are genuine **9/28**, **9/29**, and **9/30** outerthickness-two drawings. The last is a density-tight six-colour copy on a real nonedge, not a forced equality under nine colours after adding two apices.

## Native rails and palette banks

The literal K4 joined to P3, P4, or P5 has verified outerplane splits at **7/20**, **8/25**, **9/30**. In six colours their path alternates in the same two remaining names. The P3 wire also has examples of all four combinations of whether each sheet contains an end-to-end path avoiding its middle vertex. This distinguishes real geometric bypasses from a relation on formal terminal labels.

The literal K3 joined to two, three or **four independent pairs** has verified outerplane splits at **7/17**, **9/24**, **11/31**. In six colours all actual pairs draw from one common palette of three names. A different K2-guarded **9/27** chart imposes exact pair intersection by a crosswise three-vertex path. All 120 ordered pair assignments that meet the intersection condition extend in the four available light hues.

## Capacity of a common old triangle

A graph with two outerplane layers cannot have nine distinct sites all joined to the same three old vertices, whether or not the old vertices form a triangle. Indeed, in each layer keep a two-edge path through each new site that has at least two old neighbours on that layer. The three old sites become a multigraph after suppressing these distinct length-two paths. A pair can occur at most twice, since three paths would give an outerplanarity obstruction K2,3. A doubled pair must be a bridge of the simple graph of kept old pairs: otherwise a route around a simple cycle of that graph, lifted through its distinct private sites, gives a third internally disjoint path of length at least two and hence the same obstruction. On three vertices the multigraph has at most four edges: either two doubled bridges, or an undoubled triangle, or fewer. Each new site has a majority of its three spokes on one of the two layers. There can thus be at most eight new sites. The verified four-pair chart attains this bound with four real port edges.

Run `python verify.py` to replay all literal cone rotations, proper words, the distributed gate table and four bypass profiles using the Python standard library.
