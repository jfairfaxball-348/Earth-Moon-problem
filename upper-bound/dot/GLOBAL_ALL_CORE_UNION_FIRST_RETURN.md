# First-return cut across all original cores, disjoint escape and frozen representatives

1 January 2027, 14:25 UK. **Upper bound remains 12.** Direct all-order obstruction: after a balanced maximum-independent-set exchange, must eliminate replacement cores disjoint from the old core and also force insufficient return capacity. The previous single-core inequality left disjoint return unrestricted. Use the UNION of ALL actual old cores instead, and exact original degrees, to localize any disjoint escape. Arbitrary G,H; no upper bound on order, no BK.

## 1. Disjoint escape must use genuinely returned owners, and pays ten outside contacts at each

Let I be any maximum independent set in arbitrary globally minimum biplanar non11-colourable G. R=G-I. Let U be the vertex union of ALL induced 11-critical cores of R, not a chosen disjoint packing. Thus R-U is 10-colourable (otherwise contains another such core in U). Write W=V(R)-U. Choose independent X subset U, Y=N_I(X), |Y|=|X|, hence I'=I-Y+X maximum. The X vertices need not all be tight for this section.

Let K' be ANY induced 11-critical graph of G-I'. If it is disjoint from U, then K' is contained in G[W union Y]. It MUST contain some y in Y, because W is 10-colourable. Further, Y is independent, so EVERY y in Y intersect V(K') must have at least ten neighbours in W. Therefore
    |N_G(y) intersect U| <= d_G(y)-10,
and in particular
    |N_G(y) intersect X| <= d_G(y)-10.
Each y in Y has at least one actual X contact by definition. Thus:
* original d11 y which occurs in a disjoint replacement has exactly ONE neighbour in the entire U, that neighbour in X; all its remaining ten original neighbours are in W AND in K'. It is tight in K' and has unique I' owner equal to that old selected x.
* original d12 y occurring in a disjoint replacement has at most two neighbours in U; if exactly two it is tight (all ten W neighbours retained), with one or two owners in X according to those two contacts. Both U neighbours are excluded from K' by disjointness, so precisely ten remaining neighbours are retained. Its actual residual degree in G-I' is 11 if only one is in X; then it is tight in K' but not necessarily globally residual-tight. Keep this distinction.
* high y requires the same exact threshold q(y)+2; no uniform upper bound on its number of U contacts.

Define the structurally determined eligible returned-owner set
    E={y in Y: |N(y) intersect W|>=10}.
Every disjoint replacement 11-critical core lies in G[W union E]. Consequently **EVERY balanced exchange X in U for which G[W union E] is 10-colourable eliminates ALL disjoint returns to the entire U**. In particular E empty suffices, not requiring checking one core at a time. This is not an existence claim for such exchange. It reframes disjoint escape using actual full old union rather than an assumed old witness hitting. Even if X does not hit all prior cores, the disjoint statement holds, but those surviving old cores also have to be handled by the overlap argument.

A further useful exact peel: for any W0 subset W with G[W-W0] already 10-colourable, if all vertices of W0 union E can be greedily peeled at degree<=9 in G[W union E], then disjoint escape impossible. This is a standard degeneracy consequence, not a new proof that the peel is unavoidable. W itself may have high degrees despite being 10-colourable.

## 2. Simultaneous return cut budget for an arbitrary disjoint family of actual old cores

Fix ANY vertex-disjoint family of actual induced 11-critical graphs K_1,...,K_m in the SAME R=G-I. For each j let T_j be its full residual-tight vertices (d_R(v)=10). Retain X,Y,I',K' as above. Let S_j=V(K') intersect V(K_j). For every j with X intersect V(K_j) nonempty and S_j nonempty, K_j-X is 10-colourable, so S_j proper in both K_j and K'. Define sigma_j(v)=d_R(v)-d_{K_j}(v).

The cut of S_j in K' has at least ten edges. Each original cross contact goes to returned owner Y'=Y intersect V(K') or to old R-K_j via sigma_j. Hence for any set J of such j,

    10 |J| <= sum_{j in J} e_G(S_j,Y') + sum_{j in J} sum_{v in S_j} sigma_j(v)
             <= sum_{y in Y'} (d_G(y)-|N_G(y) intersect X|) + sum_{j in J} sum_{v in S_j} sigma_j(v).

There is NO repeated use of an actual returned-owner contact because the S_j are vertex-disjoint. In particular when all S_j subset T_j, sigma=0, and their cross cuts have only Y' endpoints, no edges from S_i to S_j (tight original R closure). Each of those ten cuts also has the per-vertex replacement inequality from GLOBAL_FIRST_RETURN_CUT_AND_BK_DEPENDENCY.

If all returned owners involved are original d11 and each has at least one X contact, then each has at most ten non-X contacts. Thus |J|<=|Y'|<=|X|. If |J|=|X|, EVERY owner returns, every owner has exactly one X contact, every other original neighbour of owner belongs to the disjoint union of S_j, and every cut has size ten. Each S_j is still a tight subset in K' with equal original/new boundary incidence. Since K' connected, K'=G[(union S_j) union Y']; no additional vertex can be adjacent to its union via S_j or Y'. Edge equality couples all the return cuts to the SAME owners. If |Y'|<=9, all S_j crossing boundaries must be rainbow in every respective shore 10-colouring, with all returned crossing labels monochromatic on the opposite shore. For |Y'| larger, do not presume each cut orientation without assessing the actual number of owners incident to it.

This bound still accommodates one owner per returned core and does not by itself force |J|>|X|. If X meets each K_j, then |J|<=m<=|X| already, so equality rigidity, rather than strict inequality, is the new information for that choice. Do not misrepresent it as strict global overload.

## 3. Frozen representatives in an arbitrary disjoint-core sequence

Let I_0,I_1,... be a sequence of maximum independent sets, where at step i a balanced independent X_i in the full residual-tight set of an actual critical K_i in G-I_i is exchanged for Y_i=N_{I_i}(X_i). Suppose while constructing the sequence all previously used K_i are pairwise disjoint and the removed X_i are kept in the later I sets (frozen), i.e. no Y_j uses a previously removed representative. Such a sequence is only defined as long as actual choices exist; no claim it can be continued indefinitely.

For each old x in X_i, tight closure says all its neighbours outside I_i lie in K_i. Therefore in EVERY later core disjoint from K_i, its neighbours are among the fixed original P_i(x)=N_{I_i}(x), of size d_G(x)-10. More strongly across the ENTIRE family of vertex-disjoint later distinct cores, at most d_G(x)-10 total vertices can be adjacent to frozen x, not that many per later core. Thus frozen private d11 vertices can obstruct only their unique old owner, and frozen d12 vertices at most two original owners, as possible later representatives. This is a genuinely shared arbitrary-length contact budget:
    sum_{j>i} e_G(X_i,V(K_j)) <= sum_{x in X_i}(d_G(x)-10).
It uses disjointness of the actual core family and tight closure at the time of removal, not independence of different root colour states. If eventual return occurs, use the earlier first-return cut with cumulative old owners (not blindly assume the last exchange accounts for all). The sequence cannot have pairwise disjoint nonempty cores indefinitely in a finite G, but may stop because no permissible fresh exchange exists. That is a central unavoidability obstacle: prove termination impossible or charge stopped choices to original Euler surplus, not suppose existence of the next exchange.

## 4. Exact limitation

These results eliminate a logical shortcut equating a disjoint escape with an arbitrary unrelated critical graph: a return avoiding the ENTIRE old union must contain an actual owner with at least ten neighbours outside that union, and an original d11 owner then acts as a new private tight root with no other old-core contacts. Several simultaneously intersected disjoint prior cores share a single returned-owner contact budget. Disjoint histories have a single frozen-representative incidence budget across all stages. None proves existence of an exchange that defeats the old union, eliminates all disjoint escape or can be continued until a contradiction. Need use actual old core overlap and page geometry (or stronger global extremum) to force that step; avoid treating disjointness of old witnesses as guaranteed. Universal bound unchanged.
