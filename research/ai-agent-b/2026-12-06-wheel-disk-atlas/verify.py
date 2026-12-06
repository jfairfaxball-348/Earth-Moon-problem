"""Rebuild every normalized disk-template order and check real grafts."""
import itertools as it,random
from atlas import patch_core_orders
from wheel_palette_bound import possible_hall_deficits

def main():
 T={(7,0,0):0,(7,0,1):0,(7,0,2):420,(7,1,1):0,(7,1,2):600,(7,2,2):800}
 T.update({(8,i,j):0 for i in range(3) for j in range(i,3)})
 for (k,i,j),n in T.items():
    O=patch_core_orders(k,i,j)
    assert len(O)==n,(k,i,j,len(O),n)
    for order,inside,A,B in O:
       assert len(order)==k-j and len(inside)==j and set(order)|set(inside)==set(range(k))
       assert not set(A)&set(B) and set(A)|set(B)==set(it.combinations(range(k),2))
 assert not possible_hall_deficits([0,1,2,3,4,5,6],7)
 print('Verified all 12 normalized disk template scopes.')
if __name__=='__main__':main()
