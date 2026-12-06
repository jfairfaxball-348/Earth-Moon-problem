# Arbitrarily many independent new labels on the order-38 root

Fix the labelled 38-vertex, 193-edge clique-six root. **Keep every old edge and transfer at most two old edges to the other page.** Add any number of new vertices, with arbitrary old contacts but no edges between new vertices, and allow arbitrary planar embeddings of both pages. **Every biplanar graph in this scope has a proper nine-colouring.**

There are 18,722 possible old-transfer sets of size zero, one or two. The independently checked atlas contains all 181 feasible sets: the unchanged split, 18 one-transfer splits and 162 two-transfer splits. For every other transfer set the checker identifies an explicit subdivision of K5 or K3,3 in at least one old page.

## Exact star geometry

A possible one-vertex spoke set must be a clique in the coface-pair graph for its chosen page. Two old neighbours can share a face in some drawing exactly when adding their old pair edge preserves planarity. If the pair is already an edge, an incident face suffices. For every omitted pair, the certificate contains a literal subdivision of K5 or K3,3 in the old page plus that edge. It independently checks all maximal compatible cliques. When a set of spokes is impossible, any feasible subset must drop at least one of those spokes; branch on all such deletions. This covers all feasible subsets with checked planar maximal star supports, without assuming any fixed rotation.

Across **362** rooted pages the replay checks **3,266** reusable subdivision certificates, **53,356** maximal star supports and **57,944** local spoke-set rejections. It covers **3,667,601** cross-page maximal support pairs; **2,635,534** reach new degree nine, representing **128,430** distinct old-neighbourhood unions.

## From one new label to any independent set

The final replay verifies one particular old nine-colouring per split that extends to **every** individually possible star in that split. Just three old palettes suffice for the entire atlas. In an extension with many independent new labels, delete all other new labels when considering any one of them. Its old contacts are then a feasible one-vertex support, so the selected old palette leaves it some colour. These choices can be made independently; there are no new-new edges. This proves the unbounded statement, not simply a finite sampled census.

    python -m pip install networkx
    python check.py full.json.gz
    python check_transfer.py check full.json.gz transfer-cuts.json
    python check_universal.py universal.json full.json.gz

The theorem is for this exact old labelled union and the allowed old transfers. It does not cover deleting old edges, larger transfer budgets, or adjacent new vertices.
