# Order22 J13: j41 balanced Ore excluded for all E

29 Dec 2026, 02:50 UTC. **Hand extension.** Under remaining no-K7 order22 conditions, alpha>=4 choose maximal-high independent T4, and J13 in F−T. The j41 (balanced 7-Ore) branch is impossible at every E83..88. Not a complete J13 exclusion.

Use U5, r missing exterior edges from K5 join I4, z extra J edges, h_ext=E−74−r−z for j41. From ORDER22_J13_NEXT_CONSTRAINTS g>=1 and h_ext>=2E−167; hence r+z<=8,9,8,7,6,5 for E83..88. Thus r,z<=9. In fact z<=8: only possible z9 is E84,r0, h_ext1 but all five U must then be high since full exterior degree8; impossible. In J's balanced Ore structure endpoints x,y saturated and share p, other two cliques K5 and K6. Extra edges only between these cliques. Give K6 six non-p colours and K5 distinct five among six. With <=8 extra edges Hall holds: a single K5 vertex has at most two additional neighbours (degree6 in J), and any Hall deficit on two or more rows from six would need >=10 forbidden cells. Thus all T can take p.

U vertex u has non-p list size >=7−h_u−m_u>=6−m_u (since exterior full degree8, number J neighbours=h_u+m_u−1). Let t_u be count of missing T−U edges at u and call it special when t_u>=2. Other U vertices' lists size>=6−m_u>=d_{F[U]}(u)+1, since d_U=4−(m_u−t_u) and t_u<=1. So colour all special U vertices first from distinct non-p colours, then greedily colour the others.

A special U vertex with an empty non-p list could only have m_u>=6. At most one such u, since the sum of missing degrees on any two vertices <=r+1<=10. If such u exists, r>=6 and z<=3. Its J neighbours exclude saturated endpoints and belong only to K5/K6. It cannot see all six K6 vertices (would give K7 in F). Choose a non-p colour q assigned to a K6 vertex missing u, then give K5 its distinct colours using all five non-p colours other than q, avoiding at most three extra forbidden cells (Hall needs at least five). Then q is absent at all J neighbours of u, repairing its list. This colouring preserves p at both endpoints and no other J vertex.

There are at most four special U (each needs two missing T−U edges, r<=9). Hall on their nonempty lists:
* Two lists with union<=1 require each m>=5, sum>=10. But sum on two <=r+1, so possible only r9. This forces E84,h_ext=1,g>=1, hence all U low, requiring each m>=6 (since list >=7−m), impossible.
* Three lists with union<=2 require each m>=4, sum>=12. Bound r+3<=12 forces r9 again, all U low, now need m>=5, impossible.
* Four lists with union<=3 require each m>=3, sum>=12. But four special vertices already use >=8 missing T−U edges, hence sum of missing incidence over them <=r+(r−8)<=10 (only remaining missing U-U edges could double-count).
Thus choose distinct special colours, then greedy for remaining U; T all p. Contradiction.

The remaining K7-free F22 J13 cases have j>=42 and E83..87. Independently j42 partial r<=5 list extension is being replayed in this cycle; not claimed here.