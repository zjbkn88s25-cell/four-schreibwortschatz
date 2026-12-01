"""Fail-closed publication policy; human review is mandatory."""
import re, hashlib, html
from pathlib import Path
from urllib.parse import urlparse
LICENSES={'CC0':'https://creativecommons.org/publicdomain/zero/1.0/','Public Domain':'https://creativecommons.org/publicdomain/mark/1.0/'}
for v in ('2.0','2.5','3.0','4.0'):
 for k in ('BY','BY-SA'): LICENSES[f'CC {k} {v}']=f'https://creativecommons.org/licenses/{k.lower()}/{v}/'
LICENSES['Pixabay Content License']='https://pixabay.com/service/license-summary/'
def https(u):
 p=urlparse(u or ''); return p.scheme=='https' and bool(p.hostname) and not p.username and not p.password

def check(x,root):
 def need(ok,msg):
  if not ok: raise ValueError(msg)
 need(bool(re.fullmatch('[a-z0-9-]+',x.get('id',''))),'Bild-ID')
 need(x.get('status')=='freigegeben','Keine Freigabe')
 need(x.get('lizenz') in LICENSES and x.get('lizenz_url')==LICENSES.get(x.get('lizenz')),'Lizenz nicht zugelassen')
 need(all(isinstance(x.get(k),str) and x[k].strip() for k in ('urheber','quelle','pruefdatum','alternativtext','bearbeitung','pruefer','datei','sha256','titel')),'Metadaten fehlen')
 need(https(x['quelle']),'Quell-URL')
 need(x.get('anbieter') in ('commons','openverse','pixabay'),'Anbieter')
 need(all(x.get(k) is True for k in ('lizenz_geprueft','drittrechte_geprueft','inhalt_geprueft','weitergabe_geprueft')),'Manuelle Prüfung fehlt')
 p=(root/x['datei']).resolve(); need(p.is_relative_to((root/'images').resolve()) and p.is_file() and p.suffix.lower() in ('.jpg','.jpeg','.png','.webp'),'Bilddatei')
 need(hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256'],'Datei verändert')
 return p

def credits(x):
 e=html.escape
 return f'<small>{e(x["titel"])} · {e(x["urheber"])} · <a href="{e(x["lizenz_url"],quote=True)}">{e(x["lizenz"])}</a> · <a href="{e(x["quelle"],quote=True)}">Originalquelle</a> · Bearbeitung: {e(x["bearbeitung"])}</small>'
