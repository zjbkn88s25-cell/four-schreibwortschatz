import argparse,json,sys
from pathlib import Path
P=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(P))
from validate import validate,require
a=argparse.ArgumentParser(); a.add_argument('paket',type=Path); a.add_argument('--apply',action='store_true'); args=a.parse_args()
f=P/'data/woerter.json'; old=json.loads(f.read_text()); new=json.loads(args.paket.read_text()); require(isinstance(new,list),'Liste erwartet'); require(all(isinstance(x,dict) and x.get('status')=='entwurf' and x.get('bild') is None for x in new),'Nur neue Entwürfe ohne Bild'); validate(old+new)
if args.apply:
 tmp=f.with_suffix('.tmp'); tmp.write_text(json.dumps(old+new,ensure_ascii=False,indent=2)); tmp.replace(f)
print(len(new),'Entwürfe geprüft')
