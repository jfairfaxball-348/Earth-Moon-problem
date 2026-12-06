# Exact two-cut palette atlas for adjacent twin supports

We seek an adjacent pair of new vertices with precisely the same old neighbourhood S, without changing the induced old graph. Such a pair extends an old nine-colouring precisely when S uses at most seven colours. The ten named old roots have order 21 and 99 edges. A potential obstruction has |S|≥8 and |S|≤12: size 13 would saturate the overall Euler edge ceiling, but the old two-vertex cut together with the twins would contradict five-connectivity of a saturated biplanar graph. Smaller supports extend outright.

## Exact palette combination

For each old root, remove the certified two-vertex cut {a,b}, partition the remaining vertices into two nonempty sides with no edges between them, and add the cut vertices back to both sides. On each side enumerate its proper partitions into at most nine independent classes, once each, by putting each next vertex in an admissible existing class or opening the next class.

For each side support, record its class data in separate cases for a,b having the same class or two different classes. In each case record which of their one or two named boundary classes intersect the support and the minimum number of other classes intersecting it. In a global palette the two sides must agree on the equality case and on the names of the boundary classes. Their unnamed classes can be aligned by arbitrary injections into the remaining colours: first align as many support classes across the two sides as possible, then assign the other classes freely on each side. Thus the minimum support count for a pair of records is the number of distinct marked boundary classes plus the larger of the two unnamed support counts. Taking the minimum over compatible records is exact; there are no cross-side edges outside the two cut vertices.

## Scope and replay

All 1,496,782 labelled supports of sizes 8–12 were tested on each of ten roots. Between 190 and 6,156 supports per root require at least eight old colours in every palette, with 360 independently checked SAT samples across retained and excluded classes. The retained supports are **not** biplanarity witnesses. Their geometry is a separate question.

Compile and replay in this directory:

    g++ -O3 -std=c++17 atlas.cpp -o atlas
    python verify.py --out replay

The replay uses python-sat for the independent sampled old-colourability checks and reproduces the recorded summary. It emits the decimal bitmasks of all retained supports for further exact geometry testing. A set bit v means old vertex v belongs to S.
