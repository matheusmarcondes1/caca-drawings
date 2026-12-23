"""Obras em CC0 das APIs abertas: Met, Art Institute of Chicago e Cleveland. Grava src/data/museus.json."""
import json,io,os,urllib.request; from concurrent.futures import ThreadPoolExecutor
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
H={'User-Agent':'atelie-desenho/1.0 (educational static site)'}
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=80).read()
def um(l):
    id,m,n,t,a,ano,mov=l.strip().split('|')
    try:
        if m=='MET': d=json.loads(g(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{n}')); assert d['isPublicDomain']; u,f,c=d['primaryImage'],f'https://www.metmuseum.org/art/collection/search/{n}','The Metropolitan Museum of Art'
        elif m=='AIC': d=json.loads(g(f'https://api.artic.edu/api/v1/artworks/{n}?fields=image_id,is_public_domain'))['data']; assert d['is_public_domain']; u,f,c=f"https://www.artic.edu/iiif/2/{d['image_id']}/full/843,/0/default.jpg",f'https://www.artic.edu/artworks/{n}','Art Institute of Chicago'
        else: d=json.loads(g(f'https://openaccess-api.clevelandart.org/api/artworks/{n}'))['data']; assert d['share_license_status']=='CC0'; u,f,c=d['images'].get('print',d['images']['web'])['url'],d['url'],'Cleveland Museum of Art'
        p=f'public/obras/{id}.webp'; im=Image.open(io.BytesIO(g(u))).convert('RGB'); im.thumbnail((1100,1100)); im.save(p,quality=78,method=6); th=im.copy(); th.thumbnail((360,360)); th.save(f'public/obras/{id}-p.webp',quality=72,method=6)
        return id,dict(titulo=t,artista=a,ano=ano,mov=mov,w=im.width,h=im.height,cor='#%02x%02x%02x'%im.resize((1,1)).getpixel((0,0)),fonte=f,licenca='CC0',credito=c,via=c)
    except Exception as e: print('ERRO',id,repr(e)[:150]); return None
P='src/data/museus.json'; r=json.load(open(P)) if os.path.exists(P) else {}
L=[l for l in open('scripts/museus.txt') if l.strip() and not(l.split('|')[0] in r and os.path.exists(f"public/obras/{l.split('|')[0]}.webp"))]
with ThreadPoolExecutor(4) as ex: r.update(x for x in ex.map(um,L) if x)
json.dump(r,open('src/data/museus.json','w'),ensure_ascii=False,indent=1); print(len(r))
