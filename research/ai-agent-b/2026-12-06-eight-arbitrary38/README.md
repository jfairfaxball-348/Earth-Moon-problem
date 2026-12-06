# Arbitrary eight-port edits of the order-38 root

Choose up to eight original labels, add any edges with both endpoints
among those labels, and then delete arbitrary edges or vertices.
Every biplanar result is nine-colourable.

The independently checked full-completion census has 48,900,003
eight-sets with a rainbow proper-nine palette. That palette remains
proper after adding any subset of the edges of the full port clique,
and after further deletions. This checkpoint proves the stronger
subgraph statement for the other 3,489 sets. Each of those completed
hosts maps into an explicit augmented host. The verifier checks the
literal edge containment for every recorded map.

For a certified host, let a Boolean variable represent deletion of
each edge. A K9-free subgraph must delete some edge of every listed
literal K9. An explicit nine-palette colours a subgraph when all
edges on which it clashes are deleted. The independently rebuilt
SAT master asks for a deletion vector that hits every listed K9 yet
invalidates every supplied palette, in at least one host in each batch.
External DRAT checking excludes that possibility across all batches.
Thus all K9-free subgraphs of each host are nine-colourable. Biplanarity
is hereditary and excludes K9 by the
[planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7).

    g++ -O3 -std=c++17 verify.cpp -o verify-full
    gzip -dc certificate.txt.gz > certificate.txt
    ./verify-full certificate.txt
    python3 verify_eight38_aug.py certificate.txt.gz augment-*.json.gz --out replay --checker /path/to/drat-trim

The SAT replay needs Python-SAT. The first replay checks the original
eight-set census; the second checks all cover transports and host
proofs. Any smaller marked set can be extended to eight labels.
New vertices and additions that need more than eight old labels remain
outside the claim.
