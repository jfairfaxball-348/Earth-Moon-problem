# A seven-hue support and a real shared donor corner

These are three separate constructive advances. The displayed planar pairs still admit nine colours; the exact-ten targets do not yet have two-layer certificates.

### A triangle of real outputs on a seven-colour palette

Use K4 joined to C5 as the right graph. Its seven required colours cannot be used by any output: each right vertex either contacts the output or contacts every omitted position of its nine-chromatic donor. A real triangle of three outputs cannot be coloured with the at most two remaining colours. Unlike the rank-eight construction, this uses three genuinely distinct outputs and a right graph with no seven-clique.

All three rows use Agent A's native compact two-hole chart. Exact-ten **45/248**, **45/249** and **45/250** each have full proper-nine 49-vertex planar drawings, with part sizes 125+123, 123+126 and 127+123. Every output is a single actual vertex, and two of the six reserve labels are also single actual vertices in each drawing. All edges project bijectively.

### A shared vertex in both physical donor bodies

In the rank-eight pentagon design, first identify an actual reserve of one donor with a private vertex of the other donor, then bring in the frame. This gives exact-ten **33/184**, with a full 36-vertex proper-nine drawing (93+91). The shared name is not duplicated anywhere in this drawing; it has literal neighbours in both donor bodies. One probe remains duplicated. A distinct **33/181** starts by sharing two reserves between bodies; the proper-nine drawing has 37 vertices (91+90) and has an actual seat touching both private bodies. The shared reserve also has a frame copy in the latter drawing. These are not the earlier crossed 33/181 collar graph. For each exact-ten target the checked nonloop identification maps the known non-nine parent into the new graph, and a literal ten-colouring gives the upper half.

### One real contact instead of three frame spokes

In the two-borrow-collar 30/165 construction, replace reserve contacts 8–10, 8–11, 8–12 by the actual output contact 0–8. The direct contact does exactly the job of the star in the chromatic proof. This gives **30/163** and a full 36-vertex proper-nine drawing (80+83). Both rows now have just one right label whose hue depends on a reserve star rather than a direct output contact. The six reserve incidences are the natural next seating problem.

Run `python check.py` with NetworkX. It recomputes the structural colour lower bounds, verifies the labelled projections, checks both independent rotations and replays every stored proper colouring.
