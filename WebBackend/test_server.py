import os,tempfile,unittest,time
import server
from fastapi import HTTPException
class TestInvites(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();server.DB=self.temp.name+'/test.db';os.environ['INVITE_HASH_SECRET']='test-only-secret'
 def tearDown(self): self.temp.cleanup()
 def test_disabled(self):
  with self.assertRaises(HTTPException) as ex: server.token()
  self.assertEqual(ex.exception.status_code,503)
 def test_hash(self):
  self.assertNotEqual(server.digest('secret-code'),'secret-code')
 def test_storage(self):
  with server.db() as c: c.execute('INSERT INTO invites VALUES (?,?,0)',(server.digest('test'),int(time.time())+30))
  with server.db() as c: self.assertEqual(c.execute('SELECT used FROM invites').fetchone()[0],0)
if __name__=='__main__':unittest.main()
