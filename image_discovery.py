"""Development-only candidate discovery. No automatic download or approval."""
import argparse,json,os,time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request,urlopen
P=Path(__file__).resolve().parents[1]
def request(url,params):
    with urlopen(Request(url+'?'+urlencode(params),headers={'User-Agent':'FOUR-learning-development/0.8 (manual image review)'}),timeout=30) as r:
        return json.load(r)
def discover(word,provider,fetch=request):
    q=word['wort']+' '+word['kategorie']
    if provider=='commons':
        data=fetch('https://commons.wikimedia.org/w/api.php',{'action':'query','generator':'search','gsrsearch':q,'gsrnamespace':6,'gsrlimit':5,'prop':'imageinfo','iiprop':'url|mime|extmetadata','format':'json'})
        return [dict(id='commons-'+str(p['pageid']),provider=provider,word_id=word['id'],title=p['title'],source=i.get('descriptionurl'),mime=i.get('mime'),download_url=i.get('url'),metadata=i.get('extmetadata',{}),status='entwurf') for p in data.get('query',{}).get('pages',{}).values() for i in p.get('imageinfo',[]) if i.get('mime','').startswith('image/')]
    if provider=='openverse':
        data=fetch('https://api.openverse.org/v1/images/',{'q':word['wort'],'license':'cc0,pdm,by,by-sa','page_size':5,'mature':'false'})
        return [dict(id='openverse-'+str(h['id']),provider=provider,word_id=word['id'],title=h.get('title'),source=h.get('foreign_landing_url'),author=h.get('creator'),license=h.get('license'),license_version=h.get('license_version'),license_url=h.get('license_url'),download_url=h.get('url'),status='entwurf') for h in data.get('results',[])]
    if provider!='pixabay': raise ValueError('Unbekannter Anbieter')
    key=os.environ.get('PIXABAY_API_KEY')
    if not key: raise ValueError('PIXABAY_API_KEY fehlt')
    data=fetch('https://pixabay.com/api/',{'key':key,'q':q,'lang':'de','safesearch':'true','image_type':'all','per_page':5})
    return [dict(id='pixabay-'+str(h['id']),provider=provider,word_id=word['id'],title=h.get('tags',''),source=h['pageURL'],author=h.get('user'),status='entwurf') for h in data.get('hits',[])]
def merge(old,new):
    result={(x['id'],x['word_id']):x for x in old}
    for x in new: result.setdefault((x['id'],x['word_id']),x)
    return list(result.values())
def main():
    p=argparse.ArgumentParser();p.add_argument('--provider',choices=['commons','pixabay','openverse'],required=True);p.add_argument('--limit',type=int,default=5);a=p.parse_args()
    if not 1<=a.limit<=100: p.error('limit 1–100')
    words=json.loads((P/'data/woerter.json').read_text()); f=P/'data/bildkandidaten.json'; old=json.loads(f.read_text()); new=[]
    for w in [w for w in words if not w.get('bild') and not any(c['word_id']==w['id'] and c['provider']==a.provider for c in old)][:a.limit]:
        new.extend(discover(w,a.provider));time.sleep(1)
    tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(merge(old,new),ensure_ascii=False,indent=2));tmp.replace(f)
    print(len(new),'Kandidaten; keine Freigabe, kein Bilddownload.')
if __name__=='__main__': main()
