# Excluding Catlin's graph with one high vertex of degree at most 17

29 Dec 2026, 03:07 UTC. **New local exclusion, independent exact integer coefficient replay; external review outstanding.** In any minimum-order non-11-colourable biplanar G, an induced M=C5[K3] cannot have fourteen low vertices (degree<=12 in G) and one vertex w of degree<=17 in G. This extends the repository's no-low-Catlin proposition to a range of genuinely high vertices, and applies to Theorem18's H=K5/K5-plus-sixth-vertex regime. It uses the original Catlin-cone nonbiplanarity theorem, the identification lemma, and Alon–Tarsi list-colouring criterion. No BK9 assumption. It is not a universal upper-bound proof.

## 1. Exact fixed-one-vertex list rigidity

Label Catlin M vertices 0..14, bag i = {3i,3i+1,3i+2}. Edges within bags and between consecutive cyclic bags. Fix w=0. Let N=N_M(w), eight vertices, and U=V(M)−(N∪{w}), six vertices forming K6 (bags2,3). M has independence number2. Let low vertices have arbitrary lists L(v) of size>=7, and require w to have prescribed colour p.

**Claim:** unless M is colourable from these prescriptions, all fourteen low lists have size exactly7, every N list equals one seven-set S containing p, and every U list equals a seven-set T with either T=S, or T=(S−{p})∪{q} for some q outside S. Conversely these two list forms do fail: after w=p, each N has six-set S−p and each U has this six-set plus one extra colour (p or q). U clique means the extra colour appears at most once on U; fourteen lows would need at least thirteen vertices coloured from six colours, impossible by independence number2.

First, if some y∈N lacks p in its original L(y), colour w=p and remove it. Remaining lists have size>=6 on N except y still>=7, >=7 on U. The original Proposition5's capped Alon–Tarsi polynomial check on M−w proves colourable for either type of y adjacent to w (same bag or consecutive bag). We independently verify both with explicit integer coefficients below. Thus p∈L(y) for every y∈N in any obstruction.

Now shrink to seven-element lists, preserving p on N. Suppose x,y are adjacent low vertices with differing lists and a colour c in L(x)−L(y) that can be given to x (c≠p if x∈N; any c if x∈U). Give w=p and x=c. For every remaining v, available list length is at least
    7 − [v adjacent w] − [v adjacent x AND v != y].
This bound remains valid if p=c (possible only for x∈U), since repeated losses help. It corresponds to maximum exponent cap
    6 − [v adjacent w] − [v adjacent x AND v != y]
on M−{w,x}. Up to symmetry fixing w, the ordered types (bag(x),bag(y)) are exactly (0,0),(0,1),(1,0),(1,1),(1,2),(2,1),(2,2),(2,3). A capped graph polynomial monomial with nonzero coefficient exists for all seven types except the reverse boundary type (2,1); we do NOT need or assert a list result for that type. Thus by Alon–Tarsi any unequal lists on an edge internal to N or internal to U imply colourable (for N both contain p, so difference colour not p). N is connected (bag0's remaining pair joined to bags1,4) and U is K6. Hence all seven-subsets on N equal S, and all on U equal T. This holds for every possible shrink, so original lists must each have exactly seven elements: if one had more, choose two distinct allowable seven-subsets at it while fixing a neighbour's subset in same region, and at least one differs. Finally if S≠T, boundary edge x in bag1, y in bag2 is a successful (1,2) type; to avoid colourability the difference S−T can only contain p. Since both sets seven, T=S−p+q. Claim proved.

### Exact coefficient checks

[check_catlin_one_high.py](check_catlin_one_high.py) uses the original frontier evaluation from main check_catlin.py, modulo two primes and with opposite vertex orders. Returned residues:
    spare y=1: 1998640190656062508,1079155321
    spare y=3: 2230315063899113488,842136371
    (0,0): 187341793381477056,632641802
    (0,1): 748443801875053369,1368261203
    (1,0): 504478084208999049,1126394092
    (1,1): 1307343317948779967,2095765390
    (1,2): 2050924683264137273,1050234540
    (2,1): 0,0 (not used)
    (2,2): 1164564109883786311,155050574
    (2,3): 1084273231871020143,1653878528
A nonzero exact modular evaluation of the capped polynomial proves at least one surviving coefficient nonzero; it is not a statistical inference. Independently [catw_coeff_verify.py](catw_coeff_verify.py) reconstructs M edges, gives explicit exponents for nine required successful cases, and counts signed orientations by exact integer recursion, using no original script, no random seed, no modulus and no third-party package. Coefficients in order are 1,1,2,1,1,-1,1,1,-1. All caps and total degree checked. Runtime under one second. This is stronger reproducibility than relying solely on modular evaluations. Place original check_catlin.py beside modular script if replaying that one; standalone coefficient verifier is self-contained.

## 2. Apply to one high vertex of degree<=17

Assume induced M in minimum-order counterexample G, with all vertices except w low and d_G(w)<=17. Colour J=G−M with eleven colours by minimality. Each low vertex v has eight M neighbours and at most twelve G neighbours, so list of colours absent at its exterior neighbours has size>=7. For w list size>=11−(17−8)=2, since degrees in M eight. Every choice p in L(w) must give an obstruction of the fixed-one-vertex list lemma; otherwise colour M and extend J. In particular N's lists all equal seven-set S containing ALL p∈L(w), and U's all equal seven-set T. If S≠T then S−T={p} for EVERY available p, impossible for two different p. Hence all fourteen low lists equal S, and L(w)⊆S. Equivalently the low outside palettes P(v)=[11]−L(v) all equal four-set P, and P(w)⊇P. This holds for EVERY eleven-colouring of J.

Take any outside neighbour s of any low vertex in M (exists since min degree>=11, M degree8). In every J colouring, colour(s) belongs to every low palette and to w's palette. Apply the identification lemma of delta-twelve/README with R=M: if any vertex x in M were free for s, identify and use minimality to obtain a J colouring with colour(s) absent at x, contradiction. Hence no x free. The component contractions of that lemma give a biplanar K1 join M (all fifteen attached to new vertex). This is excluded by the existing computer-assisted Catlin-cone theorem. Contradiction.

Thus this local graph cannot occur with a sole high vertex of degree13..17 (also covers all-low case). For H=K5 and a chosen high w of degree<=17, Theorem18's F1 cannot be C5[K3], even if w is in F1. The other known F1, K1 join C5[3,2,3,3,2], and arbitrary unknown one-high critical graphs remain.

## 3. Degree18 partial rigidity

If d_G(w)=18, every J colouring has >=1 available w colour. Same lemma shows all fourteen low vertices necessarily degree12 (exactly four distinct exterior colours), palettes on N equal P, on U equal either P or P−{q}+{p}, with p singleton w list if the latter. In all cases P⊆P(w). Therefore no outside vertex can meet both N and U, or both w and U: such an s would have its colour in every palette (in latter case colour(s)≠p because s adjacent w), in every J colouring, forcing full Catlin cone by identification. This is only a structural restriction, not a degree18 exclusion. For degree>=19 the w list may be empty in a J colouring, so this argument cannot apply unchanged.

No claim of literature novelty; local result depends on repo Catlin-cone theorem, which still awaits outside referee review. Universal interval unchanged.