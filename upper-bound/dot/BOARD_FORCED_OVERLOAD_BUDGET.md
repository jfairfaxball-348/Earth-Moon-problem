# Earlier bounded critical theorem now forces real overload budget in every arbitrary-order one-defect board

30 Dec 2026. H=K4 (or known q1/high-free7 setup), lex optimum S+v board K, v d_S8, all old S overloads anticomplete true Gallai D. Uses no-low-K8 plus the earlier independently replayed order<=22 classification of ordinary maxdegree8 8critical graphs (no external referee). This is a direct mathematically justified use of prior finite work at arbitrary order: NOT additional generic order search.

Any critical witness F in K is original all-low, maxdegree<=8. K8 excluded by Theorem16, Catlin (8regular order15) excluded by repository no-low-Catlin; more directly if using order<=22 theorem it is only other finite exception. Therefore |F|>=23. Non-Ore Kostochka–Yancey gives

    q_F=#degree8(F) >= ceil((5|F|−26)/7) >=13.

Every degree8(F) is degree8(K). The new high-degree8 positions in K compared with S are v plus its saturated S neighbors, at most1+8=9 (NO saturated clique assumption here). Therefore EACH critical witness has **at least FOUR existing S overloads**, all originally d12 and anticomplete entire true Gallai trap D. If v has only a saturated S-neighbor count a, then F contains at least12−a old overloads. In particular no lex one-defect optimum can have S cap7; the hypothetical counterexample must force real extra degree8 vertices elsewhere (not just the 8 neighbors of v). This proves the exact reason pure-Phi single insertion cannot directly resolve q1 orbit.

Even without order18–22 computations, order<=17 classification alone gives a weaker direct contradiction if no old overload: q_F<=9 ⇒ n<=floor((26+63)/5)=17, and Catlin q=15 impossible.

## Extreme |P|=13 board

Let P={x:d_K(x)=8} in whole K (can restrict to K-component containing v). At least13 by above. If exactly13 then every 8critical F has q_F=13, n=23 (n<=floor((26+91)/5)=23). ALL P vertices have d_F8, so all their K-neighbors belong to F. Every other F vertex has global degree7 (or less but min degree forbids less), hence ALL its K-neighbors also belong F. Thus F vertex set is closed under K adjacency; since F connected and contains v, F is the entire K-component of v. In particular the relevant board component is itself 8critical, order23, exactly13 degree8 and10 degree7 vertices; each degree8 is a common deletion candidate.

This extreme case has a strong actual boundary: every P vertex has exactly4 rainbow exterior contacts, every original low exterior vertex can meet P only in a clique, and each low exterior vertex adjacent to P has degree3 in R and9 in K (forced singleton defect exchange). These are proven all-order board constraints, now a mathematically localized order23 endpoint if its high set is minimum. Do not confuse with ruling out all arbitrary board sizes; if |P|>=14 this localization no longer follows. Prior order23 search not generally complete.

If minimize number m of S overloads over lex q1/Phi optima and m=4, then P-size =m+1+a<=13 combined with >=13 forces a=8, |P|=13, so this extreme board rigidity applies. If m>=5, need general high-support argument, not endless enumeration. No proof that min m=4 or even bounded. Universal upper bound remains12.

## Further exact structure in minimum m=4 regime

Hold S fixed and move sole defect through the entire true Gallai trap D (LEX_ONE_DEFECT_TRUE_GALLAI_TRAP). Overload count m=4 stays fixed, and each v∈D can be sole defect. For every resulting board K_v=S+v, the same q>=13 bound forces all EIGHT S-neighbors of v saturated, all 4 O overloads in the 23-vertex critical witness, all 13 degree8 vertices included, and that witness equals the connected component of K_v containing v. Removing v leaves connected S-subgraph (3connectivity), in fact a whole S-connected component P_v of size22: any edge from that component to another S vertex would be a K_v edge leaving the closed critical witness, impossible.

Thus every v in this D has its eight S-neighbors in a single S component of order22 containing ALL four original overloads. Since m=4 and every board must contain all four, **P_v is the SAME S connected component P for every v in D**. (This eliminates the potential map-to-different-components exception in this extreme regime.) All S contacts of D concentrate in this fixed 22-vertex P. Each K_v=P+v is itself 8critical with high-degree set13, its eight new saturation vertices are exactly N_S(v), and the four remaining high-degree vertices are the same fixed O. Other S components have no edge to D. For any v fixed, every low exterior neighbor z adjacent to K_v's degree8 set is a common-deletion-candidate neighbor (within K_v component), hence z cubic in original exterior R and has nine contacts in S+v (could include S components outside P unless z itself belongs D). For z in D−v, all S contacts ARE in P by the argument above.

This is a substantial extremal regime narrowing: at min m=4 all choices of v in true Gallai defect give a fixed 22-vertex S core plus one low, with every v's neighbors saturated. The remaining m>=5 case is unrestricted order and likely harder. A future local proof can exploit the fixed 4 overloads, comparing neighborhoods of different D representatives in P; no need enumerate general F23 first. No bound lowered.

### Extremal residual lock is very small, not K5

At m=4, fixed S core P has 22 vertices: four overloads O degree8, and every other vertex degree EXACTLY7 within P. Indeed P+v 8critical min degree7, and any vertex of P with degree6 would have to be adjacent v, whereas all v-neighbors have degree7 in S (P is entire S-component). No lower degrees possible.

All D contacts go to the 18 degree7 P vertices, each of which if contacting D is original d12 by the saturation/rainbow rule (at most5 outside P). Thus

    8|D| = e(D,P) <= 5*18 =90,
    |D|<=11.

In particular D cannot be the isolated K5 with no same-residual high neighbors. By ONE_DEFECT_K5_RAINBOW_RESERVOIR, every saturated blocker of such D has exactly one or all five D contacts, and full blockers form clique of size<=2. If there are f<=2 full blockers, D requires at least f + 5(8−f) >=32 DISTINCT saturated S vertices, contradict the fixed core's only18 saturation positions. This is an actual exclusion for the m=4 K5 regime, derived from all-order structure, not graph-order enumeration.

Therefore at the minimum possible overload m=4, the unique full residual Gallai trap is a non-K5 graph on at most11 low vertices, with canonical four lists and explicit 18-position carrier PO (4 overloads permanently anticomplete). Every v in this trap must form an 8critical P+v (23 vertices, e=87, 13 degree8), with P degree sequence 8^4 7^18 and all high support rainbow outside. This is a focused finite LOCAL interface mathematically forced at one extremum; larger m remains unrestricted and essential. No proof every m is small.
