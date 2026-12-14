import base64
import gzip
import json
import unittest
import zlib

from repository_corpus import documents, extract, walk


class CorpusTest(unittest.TestCase):
    def test_compressed_markdown_packets(self):
        d={"n":9,"edges":[[0,1],[2,3]],"status":"OPEN"}
        for payload in (base64.b85encode(gzip.compress(json.dumps(d).encode())),
                        base64.b85encode(zlib.compress(json.dumps(d).encode())),
                        base64.b64encode(gzip.compress(json.dumps(d).encode()))):
            a={"unreadable":[]}
            txt=b'```text\n'+payload+b'\n```\n'
            loc,obj=list(documents("control.md",txt,a))[0]
            self.assertEqual(obj,d)
            self.assertIn("open",extract(obj,"control.md",(),None)[2])
            self.assertFalse(a["unreadable"])

    def test_proof_only_nested_records(self):
        d={"n":9,"edges":[[0,1]],"status":"CONTROL",
           "planarity_cuts":[{"edges":[[2,3]],"status":"OPEN"}]}
        w=list(walk(d,"$"))
        self.assertEqual(len(w),1)
        self.assertIn("control",extract(d,"opaque.json",(),None)[2])

    def test_existing_verdict_overrides_intake_label(self):
        d={"n":9,"edges":[[0,1]],"status":"OPEN","verdict":"NOT-BIPLANAR"}
        tags=extract(d,"target.json",(),None)[2]
        self.assertIn("open",tags)
        self.assertIn("reported_nonbiplanar",tags)

    def test_compressed_edge_lists(self):
        txt=gzip.compress(b'0 1\n2 8\n')
        d=list(documents("graph.edges.gz",txt,{"unreadable":[]}))[0][1]
        self.assertEqual(extract(d,"graph.edges.gz",(),None)[:2],(9,[(0,1),(2,8)]))

if __name__=="__main__":
    unittest.main()
