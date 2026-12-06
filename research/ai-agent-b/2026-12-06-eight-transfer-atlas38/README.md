# Exact eight-transfer atlas on the order-38 root

Keep all 193 old edges of the labelled order-38 root and move exactly eight edges to their opposite old pages. Both pages may re-embed. Among **41,219,164,704,168** choices, **462,954** leave both pages planar. **79** of these have no feasible seven-edge subset. Index labels use the lexicographically sorted old edges.

The literal obstruction cover uses a three-edge prefix, branching by the first eligible retained edge that must be removed from an active subdivision, or by the least next edge if no obstruction is active. The partition does not assume monotonicity in the transfer set. The replay checks 14,308 and 4,562 literal subdivisions after incorporating inherited cuts. It then independently verifies both pages of every survivor with the Boyer–Myrvold implementation, separate from the native LR search. The compressed move chunks have SHA-256 digests in the small atlas header.

This is a census of old page assignments, not a statement about new contacts or a bound increase.

To replay, use the planarity 1.0.0 source tarball (SHA-256 9129d2429fc54c70a976cdf59b21a9c6a542466cf49747c1bbce1f27d59f4f3e, also used in the [clean shadow catalogue](../2026-12-06-clean-shadow-catalogue/README.md)). In the commands below, point SOURCE at its extracted directory. The Python checker uses NetworkX for the literal subdivision contraction audit.

    g++ -O3 -std=c++20 screen.cpp -o /tmp/screen-eight
    g++ -O3 -std=c++20 boyer_bulk.cpp -ldl -o /tmp/boyer-bulk
    INC="$SOURCE/planarity/c/graphLib"
    gcc -shared -fPIC -O3 -I"$INC" boyer_adapter.c $(find "$INC" -name '*.c' | sort) -o /tmp/boyer.so
    python check.py ../2026-12-06-all-drawing-single-stars38/full.json.gz ../2026-12-06-three-transfer-atlas38/atlas.json.gz ../2026-12-06-four-transfer-atlas38/atlas.json.gz ../2026-12-06-five-transfer-atlas38/atlas.json.gz ../2026-12-06-six-transfer-atlas38/atlas.json.gz ../2026-12-06-seven-transfer-atlas38/atlas.json.gz atlas.json.gz /tmp/screen-eight /tmp/boyer-bulk /tmp/boyer.so
