# All-order Kempe demand rank from the full degree-eight board support

30 Dec 2026. Follows BOARD_ALL_EIGHT_VERTICES_RAINBOW. Board K maxdegree8, fixed exterior R properly4colored, each x in P=degree8(K) has exactly one neighbor t_i(x) in each of four R label classes and must see these labels rainbow in every proper4coloring R. This uses the actual q1/Phi optimum, not assuming a partition of arbitrary graph. H=K4 for guaranteed high-free7 one-defect setup.

For every unordered pair i,j, form DEMAND bipartite multigraph D_ij with vertex set the active exterior positions t_i(P),t_j(P) and one edge t_i(x)t_j(x) per x in P (parallel demands allowed). Actual two-color graph R_ij includes all R vertices with labels i or j. Each demand edge must have endpoints in SAME connected component of R_ij: otherwise swap labels on one Kempe component (global label permutation to restore high K4 names if needed) to make x's exterior colors duplicate. Because high K4 edge joins its i-high and j-high, any Kempe component containing one also contains the other; swapping there can be followed by global i/j exchange, preserving relative high labels and the failure of rainbow. Thus demand-connected components must be contained in actual Kempe components, as a transitive closure.

If D_ij has m_i+m_j distinct endpoints and c_ij connected components (no isolates), then

    e(R_ij) >= m_i+m_j−c_ij.

Indeed each actual Kempe component containing k active positions needs at least k−1 actual edges, even if it uses extra Steiner vertices. Sum over six pairs:

    e(R) >= 3 sum_i m_i − sum_{i<j} c_ij.

This is an exact rank lower bound, independent of order, high degrees or length of Kempe paths. Crude c_ij<=min(m_i,m_j) yields e(R)>=1.5 sum m_i, but preserve full demand connectivity for stronger bounds. Count each actual proper4 edge in exactly one R_ij. For any subset P' of degree8 support, same inequalities with restricted demands hold; they are not independent additive bounds if actual paths overlap.

If K is itself vertex8critical, or restrict P' to common critical candidates J, every active LOW exterior position has clique fiber among P' (by board shared-contact restriction), so fiber size<=6 by no-low-K8. High position fibers may be arbitrarily large. Thus m_i low positions >=ceil((|P'|−number contacts of high h_i)/6), and pair demand multiedges are controlled by intersection of low clique fibers. Any pair of low exterior positions in different labels generates parallel demands only from vertices in intersection of two such cliques. Do not infer quotient of R or K biplanar.

Possible application: combine demand connectedness with layer-specific face incidences and high-candidate degree budgets; a constructed exterior graph cannot satisfy each pair independently without enough real edges. At present rank bound alone weak when all high support contacts the four high anchors (one position per label), and not proof of unavoidability or 11-colorability. Universal bound remains12.
