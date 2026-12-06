# Full eight-port completions of the order-38 root

Choose exactly eight original labels and complete their induced graph
to a clique, retaining every old edge. **Every resulting biplanar graph
is nine-colourable.**

The independent verifier enumerates all **48,903,492** choices. It
checks that **48,900,003** choices are rainbow in at least one of 5,857
proper-nine palettes of the root. The other **3,489** completions each
have an explicitly verified literal K9, which excludes biplanarity by
the [planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7).
Every guard is checked against the original edges plus the edges of
the corresponding completed eight-port clique. There are no omitted
sets in this full-completion scope.

    g++ -O3 -std=c++17 verify.cpp -o verify
    gzip -dc certificate.txt.gz > certificate.txt
    ./verify certificate.txt

A K9 obstruction in a completed host need not survive deletion of
edges. Partial fills and arbitrary old-edge deletions are **not**
covered by this certificate.
