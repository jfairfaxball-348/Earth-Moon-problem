# Precolor overloads to pay a one-defect singleton swap by degree-list extension

30 Dec 2026. S proper7colorable, maxdegree8, O its degree8 vertices. v singleton defect in q1/Phi optimum, no O-neighbor and d_S(v)=8. No new finite scan; this is an explicit sufficient condition for moving a chosen saturated blocker u from S to the singleton and v into S without needing 7-colorability of arbitrary Delta8 support.

Let u be saturated d_S7 neighbor of v. Suppose EVERY other saturated S-neighbor of v is adjacent to u (e.g. clique neighborhood, but star center sufficient). Fix any proper7coloring of S and precolor all overload O vertices by it (u not in O). Consider low residual D=(S−O−u)+v, lists seven colors minus those on adjacent precolored O.

For each residual S vertex w, degree in S−u+v <=7: if w gains v and had degree7, it also loses u by the assumption; if unsaturated had degree<=6; others unchanged/decrease. Vertex v has degree7 and no O neighbor. Thus actual lists have size>=degree in D: deleting O neighbors subtracts at most one label per neighbor, exactly offsets degree loss. Components not containing v already list-color via original S coloring (restrict). If component C of D containing v is non-Gallai, or has a vertex with list surplus, its degree lists color, so S−u+v proper7colorable.

In any failure, C is canonical tight Gallai. Every w in C other than v must have degree exactly7 in S−u+v and all O-neighbor colors distinct. Therefore any w in C with wu edge originally and NOT adjacent v would have d_S−u+v(w)<=6, strict surplus, contradiction. So

    if any nonoverload neighbor of u outside N(v) belongs to C, swap pays.

In particular if the connected component of S−O−u touching v's neighbors contains such a w, or if it contains a degree<=6 vertex not compensated by v, direct repair. If no such w, u's nonoverload boundary outside N(v) must lie in completely different residual components, a cut-interface condition. All assertions arbitrary order.

At lex q1 optimum u had singleton c degree2 (if degree1, swapping already gives lower potential/full coloring). Therefore successful 7coloring after swap yields another ONE-defect optimum with u as sole singleton defect, v now in S (not full proof); if u can be made to have c-degree1 by permissible exterior recoloring, the same swap would eliminate sole defect and finish. This can be combined with fixed-board orbit and K5 reservoir contact restrictions. We do not know a guaranteed star center u or a guaranteed non-Gallai/spare component. Universal upper bound remains12.
