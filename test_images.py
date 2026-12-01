import unittest,os
from unittest.mock import patch
from image_discovery import discover,merge
W={'id':'fuchs','wort':'Fuchs','kategorie':'Tiere'}
class Images(unittest.TestCase):
 def test_commons(self):
  r=discover(W,'commons',lambda *a:{'query':{'pages':{'1':{'pageid':1,'title':'File:Fox.jpg','imageinfo':[{'mime':'image/jpeg','descriptionurl':'https://commons.wikimedia.org/wiki/File:Fox.jpg'}]}}}})
  self.assertEqual(r[0]['status'],'entwurf');self.assertEqual(r[0]['word_id'],'fuchs')
 def test_empty(self): self.assertEqual(discover(W,'commons',lambda *a:{}),[])
 def test_pixabay(self):
  with patch.dict(os.environ,{'PIXABAY_API_KEY':'test'}):
   r=discover(W,'pixabay',lambda *a:{'hits':[{'id':2,'pageURL':'https://pixabay.com/example','user':'test'}]});self.assertEqual(r[0]['id'],'pixabay-2')
 def test_missing_key(self):
  with patch.dict(os.environ,{},clear=True):
   with self.assertRaises(ValueError): discover(W,'pixabay')
 def test_merge(self):
  x={'id':'commons-1','word_id':'fuchs','status':'geprüft'};self.assertEqual(merge([x],[dict(x,status='entwurf')]),[x]);self.assertEqual(len(merge([x],[dict(x,word_id='tier')])),2)
if __name__=='__main__': unittest.main()
