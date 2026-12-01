import unittest,tempfile,hashlib
from pathlib import Path
from image_policy import check,credits,LICENSES
from image_discovery import discover
from prepare_image import prepare
from PIL import Image
class Policy(unittest.TestCase):
 def test_openverse(self):
  r=discover({'id':'fuchs','wort':'Fuchs','kategorie':'Tier'},'openverse',lambda *a:{'results':[{'id':'1','license':'by'}]});self.assertEqual(r[0]['status'],'entwurf')
 def test_policy(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d); (p/'images').mkdir(); f=p/'images/a.png'; Image.new('RGB',(20,20)).save(f)
   x=dict(id='a',status='freigegeben',lizenz='CC BY 4.0',lizenz_url=LICENSES['CC BY 4.0'],urheber='Test',quelle='https://example.org/a',pruefdatum='2026-12-01',alternativtext='Test',bearbeitung='keine',pruefer='Test',datei='images/a.png',sha256=hashlib.sha256(f.read_bytes()).hexdigest(),titel='Test',anbieter='commons',lizenz_geprueft=True,drittrechte_geprueft=True,inhalt_geprueft=True,weitergabe_geprueft=True)
   self.assertEqual(check(x,p),f);self.assertIn('CC BY 4.0',credits(x))
   for k,v in [('lizenz','CC BY-NC'),('lizenz_url','https://example.org'),('status','entwurf'),('drittrechte_geprueft',False),('sha256','bad'),('datei','../a.png'),('quelle','javascript:alert(1)'),('urheber','')]:
    with self.subTest(k=k),self.assertRaises(ValueError): check(dict(x,**{k:v}),p)
 def test_optimize(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);Image.new('RGB',(2000,1000)).save(p/'a.png');r=prepare(p/'a.png',p/'b.webp');self.assertEqual(r['status'],'entwurf');self.assertEqual(Image.open(p/'b.webp').size,(1200,600))
if __name__=='__main__': unittest.main()
