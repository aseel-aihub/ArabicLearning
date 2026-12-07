import os,tempfile,time,unittest
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from fastapi.testclient import TestClient
import server
class V03(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();server.DB=self.tmp.name+'/invites.db';os.environ['INVITE_HASH_SECRET']='test-only-secret';self.client=TestClient(server.app)
 def tearDown(self): self.tmp.cleanup()
 def test_atomic(self):
  with server.db() as c:c.execute('INSERT INTO invites VALUES (?,?,0)',(server.digest('test'),int(time.time())+60))
  with ThreadPoolExecutor(max_workers=8) as pool: result=list(pool.map(lambda _:server.reserve_once('test'),range(8)))
  self.assertEqual(sum(result),1)
 def test_expired(self):
  with server.db() as c:c.execute('INSERT INTO invites VALUES (?,?,0)',(server.digest('test'),int(time.time())-1))
  self.assertFalse(server.reserve_once('test'))
 def test_endpoint_disabled(self): self.assertEqual(self.client.post('/api/voice/token').status_code,503)
 def test_real_ocr(self):
  fixture=Path('../WebApp/public/ocr-fixtures/blurry.png');res=self.client.post('/api/ocr',content=fixture.read_bytes(),headers={'content-type':'image/png'});self.assertEqual(res.status_code,200,res.text);self.assertEqual(res.json()['text'],'مطعم')
 def test_invalid_image(self): self.assertEqual(self.client.post('/api/ocr',content=b'invalid',headers={'content-type':'image/png'}).status_code,400)
 def test_wrong_origin(self): self.assertEqual(self.client.post('/api/ocr',content=b'x',headers={'content-type':'image/png','origin':'https://other.example'}).status_code,403)
if __name__=='__main__':unittest.main()
