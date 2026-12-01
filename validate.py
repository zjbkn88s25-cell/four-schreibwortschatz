import json,re
from pathlib import Path
P=Path(__file__).resolve().parent
CODES='de en ko tr ru pl uk ro sq it fr es pt el bg bs hr sr zh vi th ja uz ne fil id km my mn hi bn ur ar fa kmr ckb sw so am ti ha tzm yo'.split()
def require(ok,msg):
    if not ok: raise ValueError(msg)
def validate(words):
    require(isinstance(words,list),'Liste erwartet')
    ids=set()
    for x in words:
        require(isinstance(x,dict),'Objekt erwartet')
        i=x.get('id'); require(isinstance(i,str) and re.fullmatch('[a-z0-9-]+',i) and i not in ids,'Ungültige oder doppelte ID'); ids.add(i)
        require(all(isinstance(x.get(k),str) and x[k].strip() for k in ['wort','artikel','plural','definition','kategorie']),'Pflichtfeld fehlt')
        require(x.get('status') in ['entwurf','freigegeben'],'Status ungültig')
        t=x.get('uebersetzungen',{}); require(isinstance(t,dict) and all(k in CODES and isinstance(v,str) and v.strip() for k,v in t.items()),'Sprachcode oder Übersetzung ungültig')
    for x in words:
        r=x.get('beziehungen',[]); require(isinstance(r,list) and all(isinstance(v,str) and v in ids for v in r),'Unbekannte Wort-ID: '+x['id'])
        if x['status']=='freigegeben': require(x.get('fachpruefung') is True,'Fachprüfung fehlt')
    return ids
