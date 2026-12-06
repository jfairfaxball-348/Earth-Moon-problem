# Promoting new ports after a planar carrier is built

The [alternating page-forest builder](../2026-12-06-alternating-page-forest-carriers/README.md) need not restrict subsequent edges to its original interface labels. Find two vertices with the same current colour on a common face of one verified page. If either vertex is not yet a wire label, promote it inside its original piece: recompute the exact projected colour relation on the expanded local port set. Then add the cofacial edge and solve the updated global wire system. This introduces a real new colour constraint while preserving the other page, and keeps the local-to-global colour reduction exact.

The literal assembly here combines 18 pieces into **301 vertices and 1,675 edges**. It has 20 promotions and 12 inserted cofacial contact edges. Independent replay verifies the original page-wise joins, all 12 new edges, the final two planar pages (835 and 840 edges), a 142-label 9-core and a proper nine-colouring. The local projected relations include six intact OR pieces. Each pair still has all four joint choices, and the tested promoted port sets admit every pattern allowed by the local piece plus direct induced port edges. The colour constraints have not yet become genuinely nonlocal in this example. This distinguishes a successfully routed extra contact from an actual restriction propagated between pieces.

    python -m pip install networkx python-sat
    python check.py
    python audit.py assembly.json.gz --out /tmp/promoted-roles.json --scan-promotions

The generator is in the preceding checkpoint. Use its guided and promote options in combination. This is not a ten-colour witness.
