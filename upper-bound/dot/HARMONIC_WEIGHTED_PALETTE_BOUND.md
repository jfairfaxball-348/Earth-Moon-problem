# Harmonic weighted Lovász partition: arbitrary-degree 5+6 residual critical witnesses of order <=30

30 Dec 2026 ~13:11 UTC. New unconditional arbitrary-H/arbitrary-Δ partition reduction using harmonic weights and published KY density. It gives a mathematically forced local critical-order bound for BOTH palettes simultaneously, NOT an enumeration of original graph order. Does not itself prove 11-colorability.

## 1. Weighted potential

Take any biplanar G with positive weights c_v having normalized load

    L(v)=sum_{u~v} c_u/(c_u+c_v)<6

(as supplied by convex harmonic construction; no degree restriction). Put symmetric edge weight w(uv)=c_uc_v/(c_u+c_v), so w(uv)/c_v is the load at v. Split ALL vertices, including highs, into palettes A_i. Choose real quotas q_i with sum q_i=6. Minimize

    Phi = sum_i sum_{uv BOTH in A_i} w(uv) − sum_i q_i sum_{v in A_i} c_v.

For v in A_i, let L_j(v)=sum_{u~v,u∈A_j}c_u/(c_u+c_v). Single move i→j has change c_v[(L_j(v)−q_j)−(L_i(v)−q_i)] ≥0. Thus own excess <= every other excess. Since sum L_j<6=sum q_j, own excess strictly negative:

    L_i(v)<q_i for EVERY v∈A_i.

For every nonempty induced subgraph Q of A_i, sum internal normalized loads equals e(Q) (fractions on each edge sum to 1). Hence e(Q)<q_i |Q|. Additionally each v has fewer than 2q_i same-palette neighbors of weight>=its own, giving a degeneracy bound by minimum c in any subgraph. This is weighted Lovász with QUOTAS ON HALF-DEGREE, works even for unbounded original high degrees and arbitrary high chromatic number. No high precolor needed.

## 2. Choose populations of 5 and 6 proper colors

We want A use5 colors and B use6. If one fails, minimal induced noncolorable witness has chromatic k=6 or7, can take spanning edge-critical graph. Published KY density for k-critical:

    e(F)>= a_k |F| − b_k,
    a_k=k/2−1/(k−1), b_k=k(k−3)/(2(k−1)).

For A, k6: a=14/5=2.8, b=9/5=1.8.
For B, k7: a=10/3≈3.333, b=7/3≈2.333.
Sum a=92/15≈6.1333, total b=62/15≈4.1333. Choose quotas

    q_A = 14/5 − (9/5)/31 = 85/31 ≈2.741935,
    q_B = 10/3 − (7/3)/31 = 101/31 ≈3.258065.

Sum q=186/31=6. (Check arithmetic: 14/5−9/155=(434−9)/155=425/155=85/31; 10/3−7/93=(310−7)/93=303/93=101/31.)

Now e(F)<q_i |F| and e(F)>=a_i |F|−b_i imply (a_i−q_i)|F|<b_i, i.e. **|F|<31**. In BOTH palettes, any failure of its proper 5/6-coloring contains an induced vertex-critical witness of AT MOST THIRTY vertices, no matter how large G or original maxdegree or H. Each palette has mad <170/31 (5.484) or 202/31 (6.516) and degeneracy<=5 or6 (count nonlower neighbors), respectively.

This is an **all-order forced local interface bound**, rather than proving G through order30. One still needs global existence of a partition without such witnesses, or show each can be repaired at optimum. Small palette cliques K6 and K7 are permitted biplanar; cannot simply claim all candidate critical witnesses impossible on density grounds. Finding a finite list of them only useful if it enables uniform exchanges/occurrence contradiction.

## 3. Optimization of general quota choice

For any palette colors r_i summing11, use critical k_i=r_i+1 and asymptotic density a_i=(r_i+1)/2−1/r_i, additive b_i=(r_i+1)(r_i−2)/(2r_i). If sum a_i>6 and all r_i>=3, choose common N0=sum b_i/(sum a_i−6), q_i=a_i−b_i/N0. Then sum q=6 and every noncolorable witness order<N0. Eg 5+6 gives N0=31. For 3+4+4, sum a_i=6.1667, sum b_i=19/6≈3.167, N0=19 (compute: k4 b=2/3, k5 b=5/4 twice =>19/6; a4=5/3, a5=9/4 each gives 37/6=6.1667). Quotas q3=5/3−(2/3)/19=31/19≈1.6316; q4=9/4−(5/4)/19=83/38≈2.1842; total sum6. Hence even stronger: a weighted **3+4+4 partition has every bad palette critical witness of order<=18**, arbitrary H and Δ. Degeneracy<=3,4,4 respectively. Other all r>=3 partitions of 11 are 3+3+5: sum a=(5/3)*2+14/5=92/15≈6.1333; sum b=2*(2/3)+9/5=47/15; N0=47/2=23.5, witnesses<=23. 5+6 vs 3+4+4 balance makes some witnesses 4critical/5critical rather than 6/7critical.

This improvement is useful because local witnesses have <=18 vertices independently of full order, but their boundary high/low contacts and weights potentially unbounded. User wants arbitrary-order mechanism: primary question **can one eliminate all palette witnesses by a global weighted exchange objective?** Not useful to just enumerate 4critical/5critical up to18 and declare success: there are many valid examples.

## 4. Evidence status

Harmonic bound follows from hereditary e(G[X])<6|X| and convex log-sum-exp construction already proved in CANONICAL_WEIGHT_SOURCES. Weighted potential exchange is elementary exact, KY imported from arXiv:1209.1050; arithmetic and strict inequalities direct. No BK or no-low-K8 assumed. Universal bound remains12.
