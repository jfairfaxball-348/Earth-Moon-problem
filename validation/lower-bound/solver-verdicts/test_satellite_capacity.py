"""Small exhaustive checks of the formula and the static certificate format."""
from itertools import combinations, product
import unittest
from satellite_capacity import components, ledger, verify

class SatelliteTest(unittest.TestCase):
    def test_all_labelled_four_vertex_page_pairs(self):
        n=4;V=set(range(n));K=list(combinations(range(n),2))
        for state in product(range(3),repeat=len(K)):
            P=[[e for i,e in enumerate(K)if state[i]==h]for h in (1,2)]
            E=sorted(P[0]+P[1])
            for mask in range(1<<n):
                B={v for v in V if mask>>v&1}
                d=ledger(n,E,sorted(B))
                faces=[]
                for page in P:
                    T=[e for e in page if set(e)<=B]
                    faces.append(len(T)-len(B)+len(components(B,T))+1)
                self.assertLessEqual(sum(faces),d["face_upper"])
                self.assertGreaterEqual(d["slack"],2*d["satellites"]-sum(faces))
    def test_rejects_non_certificate(self):
        with self.assertRaises(ValueError):
            verify(3,[(0,1),(0,2),(1,2)],{"board":[]})

if __name__=="__main__":
    unittest.main()
