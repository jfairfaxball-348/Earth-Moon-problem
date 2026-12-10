# Open a true-twin seam first, then repay the capacity increase

A new checked **33-vertex, 177-edge** biplanar chart (86 + 91) has exact relaxed exterior capacity **22** and 18 actual exterior vertices. It retains the real reserved edge and admits nine colours, both before closure with the ends equal and after closure with the ends different. It is not a ten-colour witness.

The previous strict seam search asked a single deletion to create a suitable face while leaving every combined room budget unchanged. For the positive construction here, we permit a temporary increase of one instead. Delete a cross edge, insert a genuine true twin through the new face, then restore the tighter matching budget by trading edges in actual planar disks. The final remeshing is checked afresh; it need not preserve literal twin equality.

| Line | Before | Actual seam and twin | After repair |
| --- | --- | --- | --- |
| Rim-site case | 31/156, capacity 22 | Delete (7,30), twin 30 to 31; 32/162, capacity 23 | 32/170, capacity 22 |
| Second case | 32/164, capacity 23 | Delete (7,19), twin 19 to 32; 33/170, capacity 24 | 33/177, first capacity 23, then 22 |

The two layers, full marker, actual reserve and both proper colour words replay at each stage. The 33-vertex result comes from changing the drawable layout, not from counting a virtual edge. Run `python verify.py` for the standard-library check of the exact capacity and the two literal twin steps.
