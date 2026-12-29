# Remaining no-K7 order22 J13 branch: useful exact high-triple constraints

29 Dec 2026, 02:48 UTC. **Partial reduction for next iteration.** After ORDER22_J15_EXCLUSION, all remaining K7-free order22 unknown F have 83<=E<=87, alpha>=4, and any J7critical in F−T chosen with T maximizing high count must have order13. This adds restrictions for exact exterior list generation; not an exclusion of J13.

Exterior nine vertices are U5 join independent T4 minus r edges. z extra edges of F[J] beyond 7-critical J (j=e(J)>=41). Number h_ext of degree-eight exterior vertices is
    h_ext=E−33−j−r−z.
Thus number of degree-eight vertices in J is H_J=E+j−121+r+z. Write g=#degree-eight T, and M_hi,M_lo missing T−U incidences at high and low T vertices respectively; M_hi+M_lo<=r. The high T vertices have exactly 3+m_t neighbours in J (since full exterior degree is five); lows exactly 2+m_t.

### g>=1
For E85+ this holds because otherwise each high must have two T neighbours by maximal choice and F has >=16 highs but T sum28. For E83/84 with g0, count budget of low incidences and excess over two at any high vertex, <=4 or0. U5 alone contributes >=20−2h_U−r. At E83 h_U<=min(5,9−r), making this lower bound >=6 for r<=4 and >=7 for r>=5. At E84 h_U<=min(5,10−r), giving >=5 or >=6 respectively for r<=5 or r>=6. Contradiction.

### Stronger restrictions for g<=3
Any high J vertex missing all high T must have >=2 low T neighbours by maximality. At least H_J−3g−M_hi such J vertices, and low T total incidences to J=2(4−g)+M_lo. Therefore necessary
    2(E+j−125−2g) + 2(r−M_hi−M_lo)+M_lo+2z <=0.
In particular E+j−125<=2g. If equality then ALL missing edges attach high T vertices, none touch low T or are U−U, and z=0. If g=2 and equality (E+j=129), at least two high J vertices miss both high T, and each must have both low T neighbours. Each low T has J degree2 and all five U neighbours, so these two T lows are nonadjacent twins, impossible.

For g=3, even one high J vertex missing all high T would allow an independent four-set of highs directly by replacing the sole low T. Thus H_J<=9+M_hi, equivalently
    E+j+(r−M_hi)+z<=130.
For g=4, no analogous replacement bound needed, but h_ext>=4. Other necessary condition: each degree-seven U vertex must have at least one missing exterior edge (otherwise its exterior degree alone is8).

These conditions are useful when enumerating exterior missing-edge or list types: r may be as large as nine for the E84,j41 general budget, but highly constrained in the maximal-g equality cases. For j41/42 use saturated-p colouring rather than arbitrary J-colouring; for j43 the classified graph's monochromatic nonedge flexibility (ORDER22_PARTIAL_EXTERIOR) may remove singleton/empty-list cases. Remaining work: J13 E83..87, K7-containing F22. No global interval change.