"""Erzeugt eine lokale Suchliste; keine Netzwerkanfragen, keine Downloads."""
import json,csv
from pathlib import Path
from urllib.parse import urlencode
P=Path(__file__).resolve().parents[1]
words=json.loads((P/'data/woerter.json').read_text())
with (P/'bildsuchliste.csv').open('w',encoding='utf-8-sig',newline='') as f:
    out=csv.writer(f,delimiter=';'); out.writerow(['Wort-ID','Wort','Kategorie','Pixabay-Suche','Commons-Suche','Status'])
    for x in words:
        if not x.get('bild'):
            out.writerow([x['id'],x['wort'],x['kategorie'],'https://pixabay.com/images/search/?'+urlencode({'q':x['wort']}),'https://commons.wikimedia.org/wiki/Special:MediaSearch?'+urlencode({'type':'image','search':x['wort']+' '+x['kategorie']}),'Bildprüfung offen'])
print('Suchliste erstellt.')
