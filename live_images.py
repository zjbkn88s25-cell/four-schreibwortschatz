"""Bounded Commons-only draft download; never publishes or approves."""
import argparse,json,tempfile
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request,build_opener,HTTPRedirectHandler
from image_discovery import discover,P
from prepare_image import prepare
from image_policy import LICENSES
MAX=12*1024*1024

def allowed(url):
 p=urlparse(url or '')
 return p.scheme=='https' and p.netloc=='upload.wikimedia.org' and p.path.startswith('/wikipedia/commons/')
class NoRedirect(HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs): raise ValueError('Redirect gesperrt')
def download(url,target):
 if not allowed(url): raise ValueError('Download-Host nicht zugelassen')
 with build_opener(NoRedirect()).open(Request(url,headers={'User-Agent':'FOUR-learning-development/1.0 (manual review)'}),timeout=30) as r:
  if r.headers.get_content_type() not in ('image/jpeg','image/png','image/webp'): raise ValueError('Bildformat')
  data=r.read(MAX+1)
  if len(data)>MAX: raise ValueError('Datei zu groß')
  target.write_bytes(data)
def eligible(c):
 m=c.get('metadata',{}); url=m.get('LicenseUrl',{}).get('value','').replace('http://','https://',1).rstrip('/')+'/'
 return c.get('provider')=='commons' and c.get('mime') in ('image/jpeg','image/png','image/webp') and allowed(c.get('download_url')) and url in LICENSES.values() and url!=LICENSES['Pixabay Content License']
def run(out,fetch=discover,save=download):
 out.mkdir(parents=True,exist_ok=False); report=[]
 words=json.loads((P/'data/woerter.json').read_text())
 for provider in ('commons','openverse'):
  try:
   candidates=fetch(words[0],provider)
   (out/(provider+'.json')).write_text(json.dumps(candidates,ensure_ascii=False,indent=2))
   report.append({'provider':provider,'count':len(candidates)})
   if provider=='commons':
    for c in [c for c in candidates if eligible(c)][:2]:
     try:
      with tempfile.TemporaryDirectory() as d:
       raw=Path(d)/'raw';save(c['download_url'],raw)
       meta=prepare(raw,out/(str(int(c['id'].removeprefix('commons-')))+'.webp'))
      report.append({'candidate':c['id'],**meta})
     except Exception as e: report.append({'candidate':c['id'],'error':type(e).__name__})
  except Exception as e: report.append({'provider':provider,'error':type(e).__name__})
 (out/'report.json').write_text(json.dumps(report,indent=2));return report
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();print(run(a.out))
