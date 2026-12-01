"""Manual reviewed source file -> optimized local draft. Never approves images."""
import argparse, hashlib, json
from pathlib import Path
from PIL import Image, ImageOps

def prepare(source,target):
 Image.MAX_IMAGE_PIXELS=40_000_000
 with Image.open(source) as im:
  if im.format not in ('JPEG','PNG','WEBP') or getattr(im,'is_animated',False): raise ValueError('Nicht unterstütztes Format')
  im=ImageOps.exif_transpose(im).convert('RGBA'); im.thumbnail((1200,1200))
  target.parent.mkdir(parents=True,exist_ok=True)
  if target.exists(): raise FileExistsError(target)
  im.save(target,'WEBP',quality=85)
 return {'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'status':'entwurf','bearbeitung':'Verkleinert, WebP-Konvertierung, Metadaten entfernt'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('target',type=Path);a=p.parse_args();print(json.dumps(prepare(a.source,a.target),ensure_ascii=False))
