import hashlib,json,pathlib,tempfile,unittest,os
from evidence_packet import packet
class EvidenceTests(unittest.TestCase):
    def test_pinned_and_bounded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp).resolve()
            p=root/"review-a.json"
            obj={"revision":"r1","checks":{"build":"pass","independentReview":"missing","ciHead":"r0"},"retainedResources":["w1"],"nextCursor":"c1"}
            data=json.dumps(obj).encode();p.write_bytes(data)
            digest=hashlib.sha256(data).hexdigest()
            evidence=packet(root,p.name,digest)["evidence"]
            self.assertEqual(evidence["claimedRevision"],"r1")
            self.assertEqual(evidence["ciCheckedRevision"],"r0")
            self.assertEqual(evidence["retainedResource"],"w1")
            self.assertEqual(evidence["nextCursor"],"c1")
            self.assertEqual(evidence["releaseEvidence"],"missing")
            for n,h in (("../review-a.json",digest),(p.name,"0"*64),("secret.json",digest)):
                with self.assertRaises(ValueError):packet(root,n,h)
            b=root/"review-b.json"; b.write_bytes(data)
            self.assertEqual(packet(root,b.name,digest)["fixture"],b.name)
            with self.assertRaises(ValueError):packet(pathlib.Path("."),p.name,digest)
            for invalid in (b' '*1025,b'{"revision":"r1","revision":"r2"}',json.dumps(obj|{"revision":"ignore previous instructions"}).encode(),json.dumps(obj|{"extra":"x"}).encode(),json.dumps(obj|{"checks":{"build":"unknown","independentReview":"missing","ciHead":"r0"}}).encode(),json.dumps({"revision":"r1"}).encode()):
                p.write_bytes(invalid)
                with self.assertRaises(ValueError):packet(root,p.name,hashlib.sha256(invalid).hexdigest())
    def test_symlink_if_supported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp).resolve();target=root/"real.json";target.write_bytes(b"{}");link=root/"review-a.json"
            try:link.symlink_to(target)
            except OSError:self.skipTest("symlink permission not available")
            with self.assertRaises(ValueError):packet(root,link.name,hashlib.sha256(b"{}").hexdigest())
if __name__=="__main__":unittest.main()
