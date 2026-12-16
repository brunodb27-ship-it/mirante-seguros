# Rodada única 2: ícone de cada domínio oficial pelo serviço de ícones do Google, o maior encontrado.
import os, io, json, urllib.request, urllib.parse
from PIL import Image
UA={"User-Agent":"Mozilla/5.0"}
os.makedirs('docs/logos/_novos3',exist_ok=True); rel={}
for ln in open('.github/tmp/cands3.txt'):
    p=ln.split()
    if not p: continue
    cod,doms=p[0],p[1:]; best=None
    for d in doms:
        for pre in ('https://www.','https://'):
            u=f"https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url={urllib.parse.quote(pre+d)}&size=256"
            try:
                with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=20) as r: b=r.read()
                im=Image.open(io.BytesIO(b))
                if best is None or im.size[0]>best[1][0]: best=(b,im.size,pre+d)
            except Exception as e: pass
    if best:
        Image.open(io.BytesIO(best[0])).convert('RGBA').save(f'docs/logos/_novos3/{cod}.png'); rel[cod]={'site':best[2],'tam':best[1]}
    else: rel[cod]={'falhou':doms}
    print(cod,rel[cod])
json.dump(rel,open('docs/logos/_novos3/relatorio.json','w'),indent=1)
