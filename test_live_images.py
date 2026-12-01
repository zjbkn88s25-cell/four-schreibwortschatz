import unittest,tempfile,json
from pathlib import Path
from PIL import Image
from live_images import run,allowed,eligible
class Pilot(unittest.TestCase):
 def test_hosts(self):
  for u in ['http://upload.wikimedia.org/wikipedia/commons/a','https://upload.wikimedia.org.evil.test/wikipedia/commons/a','https://localhost/a']:
   self.assertFalse(allowed(u))
 def test_pilot(self):
  c=dict(id='commons-123',provider='commons',mime='image/png',download_url='https://upload.wikimedia.org/wikipedia/commons/a.png',metadata={'LicenseUrl':{'value':'https://creativecommons.org/licenses/by/4.0/'}})
  self.assertTrue(eligible(c));self.assertFalse(eligible({**c,'metadata':{}}))
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'pilot';r=run(out,lambda w,p:[c] if p=='commons' else [],lambda u,t:Image.new('RGB',(20,20)).save(t,'PNG'))
   self.assertTrue((out/'123.webp').exists());self.assertEqual(r[1]['status'],'entwurf')
 def test_failure(self):
  def fail(*a):raise OSError()
  with tempfile.TemporaryDirectory() as d:
   r=run(Path(d)/'pilot',fail);self.assertEqual(len(r),2);self.assertTrue(all('error' in x for x in r))
if __name__=='__main__':unittest.main()
