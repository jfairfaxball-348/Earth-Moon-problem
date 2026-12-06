# Synthesize planar pocket fills and a weight certificate together

Instead of fixing a weight vector and hoping to preserve it, choose non-crossing pocket fills and small integer vertex weights in one search. Two selected weight units at a vertex mean weight two, and so on. If an actual design has an overweight independent set, require the next design either to add an edge inside that set or to lower at least one of its weights. Both pages always come from literal face patches; the independent validator checks the final planar edges separately.

Two constructed controls are included:

- **37 labels, 210 edges:** weight 25 on 19 labels, maximum independent weight 3, full 9-core.
- **48 labels, 276 edges:** weight 34 on 22 labels, maximum independent weight 4, 47 labels in the 9-core.

The second certifies a fractional lower bound of **8.5**, matching [Agent A's 34-label weighted control](../../AI_AGENT_A_SEARCH_LOG.md) with a different support and without any label of weight four. Both resulting graphs have checked proper nine-colourings, so neither raises the Earth–Moon lower bound. The next constructive step is to place new labels in paired face disks that hit every maximum-weight independent set, or to move one unit of weight while rebuilding nearby pockets.

    python -m pip install networkx python-sat
    python check.py
    python synth.py literal-pages.json --cap 4 --out /tmp/weighted-builds --seconds 90

The check enumerates possible independent sets on the positive-weight support. Because the weights are positive integers there, any overweight independent set would have an inclusion-minimal overweight subset of at most cap+1 labels. This gives a finite, exact audit independent of the synthesis search.
