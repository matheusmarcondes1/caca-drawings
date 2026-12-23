"""Baixa as obras da Wikimedia, confere a licença e gera webp em public/obras."""
import urllib.error,json,re,sys,time,urllib.parse,urllib.request,io,os,html
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS=None
UA={'User-Agent':'atelie-desenho/1.0 (educational static site)'}
over=json.load(open('scripts/obras-arquivo.json')) if os.path.exists('scripts/obras-arquivo.json') else {}
def get(u,n=60):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            err=e; w=int(e.headers.get('retry-after') or 20)+1; print('429',w,u[:70],flush=True); time.sleep(w)
    raise err
def api(host,**q):
    q.update(format='json',formatversion=2)
    return json.loads(get(f'https://{host}/w/api.php?'+urllib.parse.urlencode(q)))
clean=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s or ''))).strip()
P='src/data/obras.json'; os.makedirs('src/data',exist_ok=True)
out=json.load(open(P)) if os.path.exists(P) else {}
from concurrent.futures import ThreadPoolExecutor
L=[l.strip().split('|') for l in open('scripts/obras.txt') if l.strip()]
SO=set(sys.argv[1:])
base={x[0]:dict(titulo=x[2],artista=x[3],ano=x[4],mov=x[5]) for x in L}
falta=[x for x in L if (not SO or x[0] in SO) and not(x[0] in out and os.path.exists(f'public/obras/{x[0]}.webp') and over.get(x[0],out[x[0]]['arquivo'])==out[x[0]]['arquivo'])]
arq=dict((x[0],over[x[0]]) for x in falta if x[0] in over)
wiki=[x for x in falta if x[0] not in arq]
for k in range(0,len(wiki),50):
    lote=wiki[k:k+50]; q=api('en.wikipedia.org',action='query',titles='|'.join(x[1] for x in lote),prop='pageimages',piprop='name',pilimit=50,redirects=1)['query']
    m={}
    for r in q.get('normalized',[])+q.get('redirects',[]): m[r['from']]=r['to']
    pg={p['title']:p.get('pageimage') for p in q['pages']}
    for x in lote:
        t=x[1]
        while t in m: t=m[t]
        if pg.get(t): arq[x[0]]=pg[t]
        else: print('SEM IMAGEM',x[0],x[1])
info={}; ids=list(arq)
for k in range(0,len(ids),50):
    q=api('commons.wikimedia.org',action='query',titles='|'.join('File:'+arq[i] for i in ids[k:k+50]),prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=1280,iiextmetadatafilter='LicenseShortName|Artist')['query']
    for p in q['pages']:
        if 'imageinfo' in p: info[p['title'][5:].replace(' ','_')]=p['imageinfo'][0]
def baixa(id):
    f=arq[id]; i=info.get(f.replace(' ','_'))
    if not i: return print('FORA DO COMMONS',id,f)
    try:
        m=i['extmetadata']; arqv=f'public/obras/{id}.webp'
        if os.path.exists(arqv) and id not in over: im=Image.open(arqv).convert('RGB')
        else: im=ImageOps.exif_transpose(Image.open(io.BytesIO(get(i.get('thumburl') or i['url'],8)))).convert('RGB'); im.thumbnail((1100,1100))
        (id in over or not os.path.exists(arqv)) and im.save(arqv,quality=78,method=6); th=im.copy(); th.thumbnail((360,360)); th.save(f'public/obras/{id}-p.webp',quality=72,method=6)
        out[id]=dict(base[id],w=im.width,h=im.height,cor='#%02x%02x%02x'%im.resize((1,1)).getpixel((0,0)),arquivo=f,fonte=i['descriptionurl'],licenca=clean(m.get('LicenseShortName',{}).get('value')),credito=clean(m.get('Artist',{}).get('value'))[:120])
        print('ok',id,f,'|',out[id]['licenca']); json.dump(out,open(P,'w'),ensure_ascii=False,indent=1)
    except Exception as e: print('ERRO',id,repr(e)[:120])
with ThreadPoolExecutor(1) as ex: list(ex.map(baixa,sorted(ids,key=lambda i:not os.path.exists(f'public/obras/{i}.webp') or i in over)))
out={k:{**out[k],**base[k]} for k in base if k in out}
json.dump(out,open(P,'w'),ensure_ascii=False,indent=1)
