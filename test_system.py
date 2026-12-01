import tempfile,shutil,subprocess,json,time,sys
from pathlib import Path
P=Path(__file__).resolve().parents[1]
results=[]
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'site'; shutil.copytree(P,p,ignore=shutil.ignore_patterns('wortartikel','public','__pycache__','.git'))
 f=p/'data/woerter.json'; original=f.read_bytes(); base=json.loads(original)
 def run(*args): return subprocess.run([sys.executable,*args],cwd=p,capture_output=True)
 def word(i): return dict(id=f'test-{i}',wort=f'Testwort {i}',artikel='der',plural='Testwörter',definition='Künstlicher Testdatensatz',kategorie='Test',bild=None,status='entwurf',uebersetzungen={'ko':'시험','ar':'اختبار'},beziehungen=['mantel'])
 for n in [100,1000,10000,50000]:
  f.write_bytes(original); (p/'test.json').write_text(json.dumps([word(i) for i in range(n)])); t=time.monotonic()
  for args in [('tools/import_words.py','test.json','--apply'),('build.py',),('tools/image_queue.py',)]:
   r=run(*args); assert r.returncode==0,r.stderr.decode()
  assert len(list((p/'wortartikel').glob('*.html')))==n+len(base)
  assert len(json.loads(f.read_text()))==n+len(base)
  assert 'Testwort' not in (p/'public/index.html').read_text()
  results.append(dict(n=n,seconds=round(time.monotonic()-t,3),largest_list_bytes=max(x.stat().st_size for x in p.glob('liste-*.html')),passed=True))
 f.write_bytes(original)
 for name,change in [('duplicate',{'id':'mantel'}),('missing',{'definition':''}),('status',{'status':'freigegeben'}),('relation',{'beziehungen':['unbekannt']}),('language',{'uebersetzungen':{'xx-invalid':'test'}})]:
  x=word(0); x.update(change); (p/'test.json').write_text(json.dumps([x])); r=run('tools/import_words.py','test.json','--apply'); assert r.returncode!=0 and f.read_bytes()==original; results.append(dict(test=name,rejected=True,unchanged=True))
print(json.dumps(results,indent=2))
