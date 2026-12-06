# Complete seven-port closure on the order-21 root

Select up to seven labels of the fixed order-21 root. Add arbitrary
contacts with both ends selected, then delete arbitrary original or new
edges and arbitrary vertices. Every biplanar result is nine-colourable.

The proof checks 3,071 occupancy vectors for the root's literal twin
classes. A permutation within a checked twin class is an automorphism,
so a canonical labelled representative covers all choices of the same
occupancies. This accounts for all 116,280 labelled seven-sets. The
archived proper nine-colour palettes are rainbow for representatives
counting 109,172 of those labelled sets. For the remainder, each
completed host is literally covered or relabelled onto a certified host.
All K9-free subgraphs of the certified hosts have proper-nine palettes.

For the local closures, the independent master looks for a deletion set
that breaks each supplied literal K9 and fails every supplied proper-nine
palette. The selector in the combined master requests a counterexample
in at least one host; the externally checked refutation excludes every
host. A graph containing K9 cannot be biplanar by the
[planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7).
Fewer than seven selected labels can always be extended to seven.

    python3 verify_orbit_k9_sat.py evidence-sat.json.gz --out replay --checker /path/to/drat-trim

This is a finite closure for the given graph; it does not cover adding
vertices or insertions whose endpoints need more than seven labels.
