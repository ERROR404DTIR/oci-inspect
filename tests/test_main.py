import hashlib,json,tempfile,unittest
from pathlib import Path
from main import inspect
class Tests(unittest.TestCase):
 def test_valid_layout(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); (root/'blobs/sha256').mkdir(parents=True); (root/'oci-layout').write_text('{"imageLayoutVersion":"1.0.0"}')
   blob=b'{"schemaVersion":2,"config":{},"layers":[]}'; h=hashlib.sha256(blob).hexdigest(); (root/'blobs/sha256'/h).write_bytes(blob)
   (root/'index.json').write_text(json.dumps({'schemaVersion':2,'manifests':[{'digest':'sha256:'+h,'size':len(blob)}]}))
   self.assertTrue(inspect(root)['valid'])
if __name__=='__main__': unittest.main()
