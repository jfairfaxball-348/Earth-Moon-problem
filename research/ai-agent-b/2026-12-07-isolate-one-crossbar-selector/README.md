# Make only one centre dense in the residual crossbar

Use the [shared crossbar obstruction](../../shared/2026-12-07-residual-path-extraction/README.md): the two 12/58 centres in Agent A’s 212/1196 each have at least 28 edges per page, hence are connected on each page. In a cell, contract the two private centre paths into the guard, and the three spoke sets become a universal cone over the cell’s eight-clique. The same argument closes the later two-dense-centre 107/598. The original proper-nine drawings are not affected.

## A smaller repair using two literal centre charts

Combine the actual 12/56 guard-isolated mask from [the earlier indirect support](../2026-12-07-two-indirect-spare-supports/control-45.json) with Agent A’s literal **12/59** two-choice centre. They have five and two residual choices. The ten cells use **11-label** exact-nine donors, rather than 21-label Hajós donors. In each cell, the guard is isolated on the page containing its one-edge row arm; the column has the other residual contacts. As a result the row arms can all attach at their **actual** labels when the cells are oriented onto the centre’s guardless page. Only the column label is copied in each cell.

The exact target is **133/725**. In a nine-colouring the guard’s hue must occur at a row and a column residual. It cannot occur anywhere in that cell donor: one of the guard, row or column forbids it at every label. The checked ten-word establishes equality. The target passes induced Euler. Its **143-label** proper-nine drawing has **354+371** edges, all **ten row arms real**, and exactly one physical column copy per cell. The full 133-label split remains open.

The isolated left guard breaks the two-dense-centre proof. For the next column migrations, also check for a row-to-column path on the row’s page within each cell. Guard isolation alone does not prohibit that path.

    python audit.py mixed-crossbar-133-and-143.json.gz.b64
