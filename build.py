from pathlib import Path
import json, html, re, shutil
from validate import validate
from tools.image_policy import check, credits
P=Path(__file__).resolve().parent
E=html.escape
words=json.loads((P/'data/woerter.json').read_text())
images=json.loads((P/'data/bilder.json').read_text())
assert len({x['id'] for x in words})==len(words), 'Doppelte Wort-ID'
assert len({x['id'] for x in images})==len(images), 'Doppelte Bild-ID'
for x in images: check(x,P)
lookup={x['id']:x for x in images}
def page(title,body):
    return '<!doctype html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+E(title)+'</title><style>body{background:#fff8ea;color:#10243d;font:20px/1.6 Arial,sans-serif;max-width:850px;margin:auto;padding:20px}a{color:#10243d}article,section{background:white;border-radius:20px;padding:20px;margin:16px 0}img{max-width:100%;max-height:240px}small{display:block}button{font:inherit}</style><nav><a href="index.html">Startseite</a> · <a href="wortschatz.html">Bildwörterbuch</a></nav><h1>'+E(title)+'</h1>'+body+'</html>'
validate(words)
parts=[]
out=P/"wortartikel"
if out.exists(): shutil.rmtree(out)
out.mkdir()
index=[]
for stale in P.glob("liste-*.html"): stale.unlink()
for x in words:
    assert re.fullmatch(r'[a-z0-9-]+',x['id']) and x['status'] in ['entwurf','freigegeben']
    assert all(x.get(k) for k in ['wort','artikel','plural','definition','kategorie'])
    im=lookup.get(x.get('bild')); assert not x.get('bild') or im
    picture=('<img src="'+E(im['datei'],quote=True)+'" alt="'+E(im['alternativtext'],quote=True)+'">'+credits(im)) if im else '<small>Bild noch nicht vorhanden.</small>' 
    parts.append('<article id="'+x['id']+'"><h2>'+E(x['artikel']+' '+x['wort'])+'</h2>'+picture+'<p>Mehrzahl: '+E(x['plural'])+'</p><p>'+E(x['definition'])+'</p><p>'+E(x['kategorie'])+'</p><p>'+E(' · '.join(x.get('beziehungen',[])))+'</p>'+''.join('<p lang="'+E(k,quote=True)+'">'+E(v)+'</p>' for k,v in x.get('uebersetzungen',{}).items())+'<small>Status: '+E(x['status'])+'</small></article>')
    article=parts.pop()
    (out/(x['id']+'.html')).write_text(page(x['wort'],article).replace('href="index.html"','href="../index.html"').replace('href="wortschatz.html"','href="../wortschatz.html"').replace('src="images/','src="../images/'))
    index.append((x['wort'],x['id']))
index.sort(key=lambda t:t[0].casefold())
for offset in range(0,len(index),100):
    n=offset//100+1
    links=''.join('<li><a href="wortartikel/'+i+'.html">'+E(w)+'</a></li>' for w,i in index[offset:offset+100])
    nav=(' <a href="liste-'+str(n-1)+'.html">Zurück</a>' if n>1 else '')+(' <a href="liste-'+str(n+1)+'.html">Weiter</a>' if offset+100<len(index) else '')
    (P/('liste-'+str(n)+'.html')).write_text(page('Wörter – Seite '+str(n),nav+'<ul>'+links+'</ul>'+nav))
(P/'wortschatz.html').write_text(page('Bildwörterbuch','<p>Entwicklungsansicht – nicht freigegeben.</p><a href="liste-1.html">Wörter ansehen</a>' if index else 'Keine Wörter.'))

a=json.loads((P/'data.json').read_text())['articles'][0]
(P/'bereiche.html').write_text(page('Nachschlagen','<section id="saetze"><h2>Sätze bauen</h2><p>Wer? + trägt + was?</p><p>'+E(a['examples'][0])+'</p></section><section id="texte"><h2>'+E(a['title'])+'</h2><p>'+E(a['intro'])+'</p><ol>'+''.join('<li>'+E(v)+'</li>' for v in a['steps'])+'</ol>'+''.join('<p>'+E(v)+'</p>' for v in a['examples'])+'</section><section id="richtig"><h2>Richtig schreiben</h2><p>der Mantel – die Mäntel</p><p>Weitere Artikel entstehen.</p></section><section id="lernen"><h2>Mein Lernen</h2><p>Schreibe dein Lernziel in dein Heft.</p></section><p>Alle Inhalte sind Entwürfe.</p>'))
print(f'OK: {len(words)} Wörter, {len(images)} freigegebene Bilder; statische Seiten erstellt.')

# Public export: deliberately excludes all unreviewed content and private files.
public=P/'public'
if public.exists(): shutil.rmtree(public)
public.mkdir()
(public/'index.html').write_text('<!doctype html><html lang="de"><meta charset="utf-8"><title>FOUR</title><h1>FOUR – noch nicht veröffentlicht</h1><p>Die Inhalte werden geprüft.</p></html>')

# Search index for private development only. Public export remains blocked.
search_rows=[]
for x in words:
    row={k:x[k] for k in ('id','wort','artikel','plural','definition','kategorie')}
    row['uebersetzungen']=x.get('uebersetzungen',{})
    row['merkmale']=x.get('merkmale',[])
    if x.get('bild'): row['image']=lookup[x['bild']]['datei']
    search_rows.append(row)
(P/'search-index.json').write_text(json.dumps(search_rows,ensure_ascii=False),encoding='utf-8')

(P/'bildquellen.html').write_text(page('Bildquellen',''.join('<article>'+credits(x)+'</article>' for x in images) or '<p>Noch keine freigegebenen Bilder.</p>'))
