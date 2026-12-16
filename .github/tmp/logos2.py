# Rodada única: para cada seguradora sem logo, abre o site oficial, confere que é dela
# e baixa o maior ícone que o próprio site declara (apple-touch-icon/icon); senão o ícone pelo serviço do Google.
import os, re, json, io, urllib.request, urllib.parse, unicodedata, hashlib
from html.parser import HTMLParser
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36","Accept-Language":"pt-BR"}
def get(u,t=20):
    with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t) as r: return r.geturl(), r.read(), r.headers.get('Content-Type','')
def norm(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
class P(HTMLParser):
    def __init__(s): super().__init__(); s.l=[]; s.title=''; s._t=False
    def handle_starttag(s,tag,a):
        a=dict(a)
        if tag=='link' and a.get('href') and 'icon' in (a.get('rel') or '').lower(): s.l.append((a.get('rel','').lower(),a.get('sizes',''),a['href']))
        if tag=='meta' and (a.get('property')=='og:image' or a.get('name')=='msapplication-TileImage') and a.get('content'): s.l.append(('og' if a.get('property') else 'tile','',a['content']))
        if tag=='title': s._t=True
    def handle_endtag(s,tag):
        if tag=='title': s._t=False
    def handle_data(s,d):
        if s._t: s.title+=d
def tam(sz):
    m=re.findall(r'(\d+)x(\d+)',sz or ''); return max([int(a) for a,b in m],default=0)
from PIL import Image
def dim(b):
    try: im=Image.open(io.BytesIO(b)); return im.size
    except Exception: return None
os.makedirs('docs/logos/_novos2',exist_ok=True); rel={}
for ln in open('.github/tmp/cands.txt',encoding='utf-8'):
    ln=ln.strip()
    if not ln: continue
    cod,chave,doms=ln.split('|'); doms=doms.split(); feito=False; tent=[]
    for d in doms:
        for base in (f'https://www.{d}', f'https://{d}'):
            try: url,html,ct=get(base)
            except Exception as e: tent.append(f'{base}: {type(e).__name__}'); continue
            h=html.decode('utf-8','ignore'); p=P()
            try: p.feed(h)
            except Exception: pass
            achou=norm(chave.split()[0]) in norm(h[:200000])
            tent.append(f'{url} titulo="{p.title.strip()[:80]}" chave={achou}')
            if not achou: continue
            cands=[]
            for rl,sz,href in p.l:
                u=urllib.parse.urljoin(url,href); pri=(3 if 'apple' in rl else 2 if rl=='tile' else 1 if rl!='og' else 0)
                cands.append((pri,tam(sz),u))
            cands.append((0,0,urllib.parse.urljoin(url,'/apple-touch-icon.png')))
            best=None
            for pri,t,u in sorted(cands,reverse=True):
                if u.lower().endswith('.svg') or pri==0 and 'og' and False: continue
                try: _,b,ct2=get(u,15)
                except Exception: continue
                dm=dim(b)
                if not dm or dm[0]<32: continue
                if dm[0]>1.6*dm[1] or dm[1]>1.6*dm[0]: continue  # og de banner: pula
                if best is None or dm[0]>best[1][0]: best=(b,dm,u)
                if dm[0]>=120: break
            if best is None or best[1][0]<64:
                g=f"https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url={urllib.parse.quote(url)}&size=256"
                try:
                    _,b,_=get(g); dm=dim(b)
                    if dm and (best is None or dm[0]>best[1][0]): best=(b,dm,'gstatic:'+url)
                except Exception: pass
            if best:
                Image.open(io.BytesIO(best[0])).convert('RGBA').save(f'docs/logos/_novos2/{cod}.png')
                rel[cod]={'site':url,'titulo':p.title.strip()[:100],'fonte':best[2],'tam':best[1]}; feito=True
            break
        if feito: break
    if not feito: rel[cod]={'falhou':tent}
    print(cod, rel[cod])
json.dump(rel,open('docs/logos/_novos2/relatorio.json','w'),ensure_ascii=False,indent=1)
