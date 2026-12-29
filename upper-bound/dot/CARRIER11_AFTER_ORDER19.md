# First carrier-order-eleven filter after the order-19 theorem

29 December 2026, 01:18 UTC. **Necessary condition only; one case remains.** The certified order-19 residual-member exclusion (ORDER19_REGULAR_CERTIFICATE.md and companion reductions) gives n≥20 under the repo's K8/Catlin exclusions. For fully supported F*, q(B)≥48. If B has 11 vertices, its minimum degree three implies e(B)≥17, so q(B)≤49 and e(B)≤18. Non-Ore e(F)−2n is at least 38 for n≥21, requiring q(B)≥50. Thus order eleven forces n=20.

Run the previously independent exact support-mask density filters:

    geng -q -d3 11 17:18 | /tmp/support_bound 20 > carrier11.txt
    geng -q -d3 11 17:18 | /tmp/support_check 20 > carrier11alt.txt
    diff <(sed -E 's/ e=.* profiles=/ profiles=/' carrier11.txt) carrier11alt.txt

Primary output: tested=5196, no_4_support_or_not_4colorable=5016, survivors=1, profilecount=1.
Independent checker: tested=5196 survivors=1 profiles=1. Normalized output matches exactly.

The sole survivor is graph6 JCOcaOccbZ?, e(B)=18, support4=3 support5=21, profile n=20 and d8=12. B consists of an isolated K4 on {0,3,6,9}, plus two K4s on {1,4,7,10} and {2,5,8,10} sharing the apex 10. All minimal masks are these literal K4s. There are no inclusion-minimal size-five masks. The aggregate joint support filter gives a feasible count triple (5,4,11), not necessarily a graph. The three actual supporting group sizes remain variables.

For the sole profile e(F)=76, q(B)=48, n=20, hence equality at 12+e(F)−2n=48; the reduced F∪B has 174 edges on 31 vertices (6*31−12). It must be a union of two triangulations, and each low vertex has exactly four B neighbours. No high edge is triangle-deficient by the prior necessary triangle count, because every B edge belongs to a literal K4. Thus the current carrier-11 filter stops at this one saturated graph/profile. [ORDER20_76_NO_K7.md](ORDER20_76_NO_K7.md) now proves that its critical F must contain a K7, using the J13 classification and independently checked exterior list-extension cases. The K7-containing order-20 case is the remaining bottleneck. Not a proof of existence of F or of a universal upper-bound change.

Source and replay use existing support_bound.cpp, support_check.cpp and joint_support.py from this branch. No new generator or heuristics.
