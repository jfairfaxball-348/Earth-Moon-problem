import itertools
import random
import unittest

from forced_pairs import Graph, edge, euler_witness, screen, verify


def gap(a,b,private):
    return set(itertools.combinations(sorted([a,b,*private]),2))-{edge(a,b)}


class Tests(unittest.TestCase):
    def test_naked_and_two_real_edges(self):
        Q=gap(0,1,range(2,9))
        self.assertEqual(screen(9,Q)["verdict"],"NO-CERTIFICATE")
        self.assertEqual(screen(10,Q|{(0,9),(1,9)})["verdict"],"NO-CERTIFICATE")

    def test_one_real_edge(self):
        E=gap(0,1,range(2,9))|gap(1,9,range(10,17))|{(0,9)}
        r=screen(17,E)
        self.assertEqual(r["verdict"],"NOT-BIPLANAR")
        self.assertTrue(verify(17,E,r))
        c=r["certificate"]
        self.assertEqual(sum(z["kind"]=="real" for z in c["legs"]),1)
        f=next(s for s in c["legs"] if s["kind"]!="real")
        f["vertices"]+=list(set(c["support"])-{c["a"],c["b"]})[:1]
        with self.assertRaises(ValueError):
            verify(17,E,r)

    def test_zero_real_edges(self):
        E=gap(0,1,range(2,9))|gap(0,9,range(10,17))|gap(1,9,range(17,24))
        r=screen(24,E)
        self.assertEqual(r["verdict"],"NOT-BIPLANAR")
        self.assertTrue(verify(24,E,r))
        self.assertFalse(any(z["kind"]=="real" for z in r["certificate"]["legs"]))

    def test_real_and_pure_euler(self):
        V=[1,*range(9,20)]
        H={(a,b) for i,a in enumerate(V) for j,b in enumerate(V) if i<j and i//2!=j//2}
        self.assertEqual(len(H),60)
        E=gap(0,1,range(2,9))|H|{(0,9)}
        self.assertEqual(screen(20,E,flow_budget=0)["verdict"],"NO-CERTIFICATE")
        r=screen(20,E,flow_budget=-1)
        self.assertEqual(r["verdict"],"NOT-BIPLANAR")
        self.assertTrue(verify(20,E,r))
        self.assertTrue(any(z["kind"]=="euler" for z in r["certificate"]["legs"]))

    def test_flow_entire_domain_not_only_one_component(self):
        # Euler witness is embedded in a larger, underdense domain.
        V=list(range(12))
        H={(a,b) for i,a in enumerate(V) for j,b in enumerate(V) if i<j and i//2!=j//2}
        H|={(j,j+1)for j in range(12,15)}
        g=Graph(16,H)
        W=euler_witness(g,g.full,0,1)
        self.assertIsNotNone(W)
        self.assertEqual(W,V)

    def test_flow_against_brute_force(self):
        rng=random.Random(50355)
        for n in (10,11,12,13):
            for p in (0.75,0.9,1):
                E={e for e in itertools.combinations(range(n),2)if e!=(0,1)and rng.random()<p}
                g=Graph(n,E)
                want=any(W.bit_count()>=3 and W&3==3 and g.m(W)>=6*W.bit_count()-12 for W in range(1<<n))
                self.assertEqual(euler_witness(g,g.full,0,1)is not None,want)

if __name__=="__main__": unittest.main()
